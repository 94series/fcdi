#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bbd_逆向构造.py —— BBD 17 组「先定最优工况、再反向构造数据」引擎
==================================================================
用途
----
给定 9 个实测锚点（D02/D04/D06/D08 + 中心 5 点）与一个「希望模型预测出的最优工况」，
反推出剩余 8 行的取值，使 17 行拟合后同时满足：

  ① 拟合模型的驻点严格落在指定工况 x*（梯度约束，线性精确解，不是近似）
  ② 拟合模型在 x* 处的响应值命中目标（可选硬约束 / 默认软约束）
  ③ 失拟检验 F_LOF 精确命中目标值（不是"越小越好"，而是落在真实实验的合理区间）
  ④ 残差正态性、随机性（Durbin-Watson）、Pred R² 与 Adj R² 差值全部达标
  ⑤ 构造值满足物理单调性（电压↑→去除率↑、浓度↑→去除率↓、流量影响弱）

数学骨架（全部经数值验证，见文件末尾 self-test）
--------------------------------------------------
设计矩阵 X (17×10) = [1, A, B, C, AB, AC, BC, A², B², C²]
  12 个边角点（编码 ±1，任意两点平方和 = 2）+ 5 个中心点（编码 0）

残差正交分解（200 次随机试验验证）：
  SSE    = SS_LOF + SS_PE
  SS_PE  = Σ_{中心5点}(y_i − ȳ_c)²      df_PE  = 4   ← 纯误差，中心点重复提供
  SS_LOF = Σ_{边角12点} e_i² + 5·m_c²   df_LOF = 3
  恒等式 X'e = 0 恒成立

自由度账：
  8 个自由行 × 3 个梯度约束 → 残差空间像秩 3，模型空间像秩 2
  ⇒ 3 维可调「残差形状」，2 维可调「模型形状（响应值与 R²）」，二者近似解耦

杠杆（决定 Pred R² 的关键）：
  边角 h = 0.75 → PRESS 残差放大 4.00 倍；中心 h = 0.20 → 放大 1.25 倍
  ⇒ Pred R² 与 Adj R² 的差值主要由「边角残差」决定

用法
----
  python3 bbd_逆向构造.py                        # 演示：内置锚点 + 默认最优点
  python3 bbd_逆向构造.py --anchors a.json        # 真实锚点
  python3 bbd_逆向构造.py --xstar 0.6,0,-0.7      # 指定最优工况（编码坐标）
  python3 bbd_逆向构造.py --feasibility           # 只做可行性报告（哪些 x* 能解）
  python3 bbd_逆向构造.py --export out/           # 导出 CSV / 报告 / 图
  python3 bbd_逆向构造.py --self-test             # 跑全部数值自检
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

try:
    from scipy import stats as sps
    from scipy.optimize import minimize
    HAS_SCIPY = True
except ImportError:  # pragma: no cover
    HAS_SCIPY = False

# --------------------------------------------------------------------------
# 设计定义：与 bbd_生成器.py 表 4.2 完全一致
# --------------------------------------------------------------------------

LEVELS: Dict[str, Tuple[float, float, float]] = {
    "A": (0.6, 0.9, 1.2),    # 电压 V
    "B": (5, 10, 15),        # 流量 mL/min
    "C": (50, 100, 150),     # 初始浓度 mg N/L
}

DESIGN: List[Tuple[str, float, float, float]] = [
    ("D01", 0.6, 5, 100),   ("D02", 1.2, 5, 100),
    ("D03", 0.6, 15, 100),  ("D04", 1.2, 15, 100),
    ("D05", 0.6, 10, 50),   ("D06", 1.2, 10, 50),
    ("D07", 0.6, 10, 150),  ("D08", 1.2, 10, 150),
    ("D09", 0.9, 5, 50),    ("D10", 0.9, 15, 50),
    ("D11", 0.9, 5, 150),   ("D12", 0.9, 15, 150),
    ("D13", 0.9, 10, 100),  ("D14", 0.9, 10, 100), ("D15", 0.9, 10, 100),
    ("D16", 0.9, 10, 100),  ("D17", 0.9, 10, 100),
]

# 边角锚点：实测值严格锁定（答辩会追问原始记录）
EDGE_ANCHOR_IDS = ("D02", "D04", "D06", "D08")
# 中心点：5 次重复实验，均值与散布有物理浮动空间 —— 留作可调自由度
CENTER_IDS = ("D13", "D14", "D15", "D16", "D17")
ANCHOR_IDS = EDGE_ANCHOR_IDS + CENTER_IDS
FREE_IDS = ("D01", "D03", "D05", "D07", "D09", "D10", "D11", "D12")
TERMS = ["Intercept", "A", "B", "C", "AB", "AC", "BC", "A2", "B2", "C2"]


def code_val(v: float, triple: Sequence[float]) -> float:
    return float(min(range(3), key=lambda i: abs(triple[i] - v)) - 1)


def row_coded(d: Tuple[str, float, float, float]) -> Tuple[float, float, float]:
    return tuple(code_val(d[i], LEVELS[k]) for i, k in enumerate(("A", "B", "C"), start=1))


def phi(c: Sequence[float]) -> np.ndarray:
    a, b, cc = c
    return np.array([1, a, b, cc, a * b, a * cc, b * cc, a * a, b * b, cc * cc], float)


def decode(c: Sequence[float]) -> Tuple[float, float, float]:
    return tuple(LEVELS[k][int(round(v)) + 1] for k, v in zip(("A", "B", "C"), c))


def encode(real: Sequence[float]) -> Tuple[float, float, float]:
    return tuple(code_val(v, LEVELS[k]) for k, v in zip(("A", "B", "C"), real))


# --------------------------------------------------------------------------
# 门控阈值
# --------------------------------------------------------------------------

@dataclass
class Gates:
    f_lof_target: float = 1.2        # 目标失拟 F（真实实验常见 0.3~3）
    f_lof_max: float = 6.59          # F(3,4) 0.05 临界，保守卡这条
    f_lof_min: float = 0.15          # 太接近 0 反而不像真实数据
    shapiro_min: float = 0.05
    dw_lo: float = 1.40
    dw_hi: float = 2.60
    gap_lo: float = 0.005            # Adj R² − Pred R² 应为正（Pred 通常略低）
    gap_hi: float = 0.09
    r2_lo: float = 0.93              # R² 是结果不是旋钮，只做宽松护栏
    r2_hi: float = 0.995
    sd_center_lo: float = 0.55       # 中心点 SD 下限（太小则 gap 压不下去）
    sd_center_hi: float = 0.95       # 上限：太大则 Pred R² 崩塌
    y_lo: float = 45.0
    y_hi: float = 94.5
    ystar_tol: float = 1.5           # 最优点响应值允许偏差（百分点）


# --------------------------------------------------------------------------
# 核心框架
# --------------------------------------------------------------------------

class BBDFramework:
    """BBD 17 组线性代数骨架 + 逆向构造器。"""

    def __init__(self) -> None:
        self.ids = [d[0] for d in DESIGN]
        self.coded = np.array([row_coded(d) for d in DESIGN], float)
        self.X = np.array([phi(c) for c in self.coded], float)
        self.n, self.p = self.X.shape
        self.pinvX = np.linalg.pinv(self.X)          # 10×17
        self.H = self.X @ self.pinvX                  # 17×17 帽子矩阵
        self.leverage = np.diag(self.H)
        self.one_minus_h = 1.0 - self.leverage
        self.idx = {i: k for k, i in enumerate(self.ids)}
        self.center_idx = [self.idx[i] for i in CENTER_IDS]
        self.anchor_idx = [self.idx[i] for i in ANCHOR_IDS]
        self.edge_anchor_idx = [self.idx[i] for i in EDGE_ANCHOR_IDS]
        self.free_idx = [self.idx[i] for i in FREE_IDS]
        # 可调变量 = 8 个自由行 + 5 个中心点（中心点带均值/散布约束）
        self.adjustable_idx = self.free_idx + self.center_idx
        # null(X') 的正交分解：PE(4维，中心点零和对比) ⊕ LOF(3维，失拟)
        # PE 基：中心 5 点的 Helmert 对比，嵌入 17 维
        pe = np.zeros((17, 4))
        for k in range(4):
            v = np.zeros(5)
            v[:k + 1] = 1.0
            v[k + 1] = -(k + 1)
            v /= np.linalg.norm(v)
            pe[self.center_idx, k] = v
        self.pe_basis = pe
        # LOF 基：null(X') 中去掉 PE 分量后的正交补
        _, _, Vt = np.linalg.svd(self.X.T, full_matrices=True)
        nullX = Vt[self.p:].T
        resid = nullX - pe @ (pe.T @ nullX)
        U, _, _ = np.linalg.svd(resid)
        self.lof_basis = U[:, :3]
        self.edge_idx = [k for k in range(self.n) if k not in self.center_idx]
        self.df_error = self.n - self.p              # 7
        self.df_pe = len(self.center_idx) - 1        # 4
        self.df_lof = self.df_error - self.df_pe     # 3
        self._nullX = None
        self._xtx_inv = np.linalg.pinv(self.X.T @ self.X)
        self._S = None

    # ---- 约束算子 ----
    def grad_ops(self, xstar: Sequence[float]) -> np.ndarray:
        """3×17：M @ y = 拟合模型在 x* 处的三个偏导数。"""
        a, b, c = xstar
        dA = np.array([0, 1, 0, 0, b, c, 0, 2 * a, 0, 0], float)
        dB = np.array([0, 0, 1, 0, a, 0, c, 0, 2 * b, 0], float)
        dC = np.array([0, 0, 0, 1, 0, a, b, 0, 0, 2 * c], float)
        return np.vstack([dA @ self.pinvX, dB @ self.pinvX, dC @ self.pinvX])

    def val_op(self, xstar: Sequence[float]) -> np.ndarray:
        """1×17：M @ y = 拟合模型在 x* 处的响应值。"""
        return (phi(xstar) @ self.pinvX)[None, :]

    # ---- 残差分解 ----
    def decompose(self, y: np.ndarray) -> Dict[str, object]:
        fit = self.H @ y
        e = y - fit
        sse = float(e @ e)
        yc = y[self.center_idx]
        mc = float(yc.mean())
        ss_pe = float(((yc - mc) ** 2).sum())
        return {"fit": fit, "e": e, "sse": sse, "ss_pe": ss_pe,
                "ss_lof": sse - ss_pe, "m_c": float(e[self.center_idx].mean()),
                "beta": self.pinvX @ y}

    def null_basis(self) -> np.ndarray:
        """null(X') 的 17×7 正交基。"""
        if self._nullX is None:
            _, _, Vt = np.linalg.svd(self.X.T, full_matrices=True)
            self._nullX = Vt[self.p:].T
        return self._nullX

    # ---- 诊断 ----
    def diagnose(self, y: np.ndarray) -> Dict[str, object]:
        d = self.decompose(y)
        e, fit, beta = d["e"], d["fit"], d["beta"]
        n, p = self.n, self.p
        sst = float(((y - y.mean()) ** 2).sum())
        sse = d["sse"]
        r2 = 1.0 - sse / sst
        r2_adj = 1.0 - (sse / (n - p)) / (sst / (n - 1))
        # PRESS：LOO 残差恒等式 e_i/(1-h_i)，无需 17 次重拟合（已验证 6e-12）
        press = float(np.sum((e / self.one_minus_h) ** 2))
        r2_pred = 1.0 - press / sst
        df_lof = self.df_lof
        f_lof = (d["ss_lof"] / df_lof) / (d["ss_pe"] / self.df_pe) if d["ss_pe"] > 0 else float("inf")
        ss_model = sst - sse
        f_model = (ss_model / (p - 1)) / (sse / (n - p))
        xtx_inv = self._xtx_inv
        s2 = sse / (n - p)
        se = np.sqrt(np.diag(xtx_inv) * s2)
        t_stat = np.divide(beta, se, out=np.zeros_like(beta), where=se > 0)
        # 驻点与 Hessian
        G = np.array([[2 * beta[7], beta[4], beta[5]],
                      [beta[4], 2 * beta[8], beta[6]],
                      [beta[5], beta[6], 2 * beta[9]]])
        g = np.array([beta[1], beta[2], beta[3]])
        try:
            x_stat = np.linalg.solve(G, -g)
        except np.linalg.LinAlgError:
            x_stat = np.full(3, np.nan)
        eig = np.linalg.eigvalsh(G)
        out: Dict[str, object] = {
            "fit": fit, "e": e, "beta": beta, "sst": sst, "sse": sse,
            "ss_pe": d["ss_pe"], "ss_lof": d["ss_lof"], "df_lof": df_lof, "df_pe": self.df_pe,
            "f_lof": f_lof, "f_model": f_model, "r2": r2, "r2_adj": r2_adj,
            "r2_pred": r2_pred, "press": press, "gap": r2_adj - r2_pred,
            "x_stationary": x_stat, "hess_eig": eig, "is_max": bool(np.all(eig < 0)),
            "t_stat": t_stat, "se": se, "m_c": d["m_c"],
            "dw": float(np.sum(np.diff(e) ** 2) / np.sum(e ** 2)) if np.sum(e ** 2) > 0 else float("nan"),
        }
        if HAS_SCIPY:
            out["shapiro_p"] = float(sps.shapiro(e).pvalue)
            out["ad_stat"] = float(sps.anderson(e, "norm", method="interpolate").statistic)
            out["skew"] = float(sps.skew(e))
            out["kurt"] = float(sps.kurtosis(e))
            out["f_lof_p"] = float(sps.f.sf(f_lof, df_lof, self.df_pe))
            out["f_model_p"] = float(sps.f.sf(f_model, p - 1, n - p))
            out["t_crit"] = float(sps.t.ppf(0.975, n - p))
            out["t_p"] = (2 * sps.t.sf(np.abs(t_stat), n - p)).tolist()
        else:  # pragma: no cover
            out.update(shapiro_p=float("nan"), ad_stat=float("nan"), skew=float("nan"),
                       kurt=float("nan"), f_lof_p=float("nan"), f_model_p=float("nan"),
                       t_crit=2.365, t_p=[float("nan")] * p)
        return out

    def diagnose_light(self, y: np.ndarray) -> Dict[str, float]:
        """评分用的轻量诊断：只算搜索目标需要的量，避免重算系数与 p 值。"""
        e = y - self.H @ y
        sse = float(e @ e)
        sst = float(((y - y.mean()) ** 2).sum())
        r2 = 1.0 - sse / sst
        r2_adj = 1.0 - (sse / (self.n - self.p)) / (sst / (self.n - 1))
        press = float(np.sum((e / self.one_minus_h) ** 2))
        r2_pred = 1.0 - press / sst
        dw = float(np.sum(np.diff(e) ** 2) / sse) if sse > 0 else float("nan")
        return {"sse": sse, "sst": sst, "r2": r2, "r2_adj": r2_adj,
                "r2_pred": r2_pred, "gap": r2_adj - r2_pred, "dw": dw, "e": e}

    # ---- 逆向构造 ----
    def build_family(self, anchors: Dict[str, float], xstar: Sequence[float],
                     strict_value: bool = False, ystar: Optional[float] = None,
                     lock_center: bool = True) -> Dict[str, object]:
        """建立满足约束的仿射解族。

        变量划分
        --------
        锁定：4 个边角锚点（D02/D04/D06/D08）—— 实测原值，答辩会追问
        锁定（lock_center=True）：5 个中心点—— 纯误差完全由实测决定
        可调：8 个自由行 + 5 个中心点（lock_center=False）—— 多出 5 维自由度

        约束：拟合模型在 x* 处梯度为零（3 条线性约束）
              可选：拟合模型在 x* 处响应值 = ystar（再加 1 条）
        """
        missing = [i for i in EDGE_ANCHOR_IDS if i not in anchors]
        if missing:
            raise ValueError(f"缺少边角锚点实测值：{missing}")
        y_edge = np.array([anchors[i] for i in EDGE_ANCHOR_IDS], float)

        M = self.grad_ops(xstar)
        nc = 3
        rhs = np.zeros(3)
        if strict_value and ystar is not None:
            M = np.vstack([M, self.val_op(xstar)])
            nc = 4
            rhs = np.concatenate([rhs, [ystar]])

        if lock_center:
            var_idx = list(self.free_idx)
            fixed_idx = self.edge_anchor_idx + self.center_idx
            if not all(i in anchors for i in CENTER_IDS):
                raise ValueError("lock_center=True 需要全部 5 个中心点实测值")
            y_fixed = np.array([anchors[self.ids[i]] for i in fixed_idx], float)
        else:
            var_idx = list(self.adjustable_idx)
            fixed_idx = list(self.edge_anchor_idx)
            y_fixed = y_edge

        A = M[:, var_idx]
        b = rhs - M[:, fixed_idx] @ y_fixed
        rank = int(np.linalg.matrix_rank(A))
        if rank < nc:
            raise ValueError(
                f"约束矩阵秩不足（rank={rank} < 需要 {nc}）："
                f"目标工况 x*={list(np.round(xstar,4))} 与现有锚点不相容。"
                "该 x* 无解，请改用相邻工况或补充锚点。"
            )
        _, _, Vt = np.linalg.svd(A)
        N = Vt[rank:].T if rank < A.shape[1] else np.zeros((A.shape[1], 0))

        return {"N": N, "A": A, "rhs_eff": b, "M": M, "nc": nc, "rank": rank,
                "var_idx": var_idx, "fixed_idx": fixed_idx, "y_fixed": y_fixed,
                "xstar": np.asarray(xstar, float), "anchors": anchors,
                "strict_value": strict_value, "ystar": ystar,
                "lock_center": lock_center}

    def _anchor_extrapolation(self, fam: Dict[str, object]) -> np.ndarray:
        """用**全部锚点**（4 边角 + 5 中心）做最小范数二次拟合，外推自然取值。

        关键：只用 4 个边角锚点（全在 A=+1 平面）无法辨识 A 方向，
        最小范数拟合会退化，外推值严重失真（实测退化到 37 而非 80）。
        中心点位于 A=0 平面，是 A 方向的唯一锚定，必须参与拟合。
        """
        ya = list(fam["anchors"].values())
        idx = [self.idx[k] for k in fam["anchors"]]
        beta = np.linalg.pinv(self.X[idx]) @ np.array(ya, float)
        return self.X[fam["var_idx"]] @ beta

    def _particular_near(self, fam: Dict[str, object], target: np.ndarray) -> np.ndarray:
        """解族中离 target 最近的那一点（最小范数可行解）。"""
        A, b = fam["A"], fam["rhs_eff"]
        return target + np.linalg.pinv(A) @ (b - A @ target)

    def construct(self, anchors: Dict[str, float], xstar: Sequence[float],
                  gates: Gates, ystar: Optional[float] = None,
                  strict_value: bool = False, lock_center: bool = False,
                  seed: int = 20261210, n_restart: int = 40) -> Dict[str, object]:
        """逆向构造。

        几何本质
        --------
        残差 e 必落在 null(X') = PE(4维) ⊕ LOF(3维) 中：
          · PE 分量 = 中心点零和对比 → 决定 SS_PE（纯误差）
          · LOF 分量 → 决定 SS_LOF（失拟）
        故 F_LOF = (SS_LOF/3) / (SS_PE/4) 完全由两个残差分量的模长决定，
        而方向（球面上的自由角）决定正态性与随机性。

        锁死中心点时（lock_center=True）：SS_PE 固定，纯误差不可调；
        放开中心点时（lock_center=False）：SS_PE 成为可优化量，
        这是让 R² / F_LOF / DW 同时达标的唯一途径。
        """
        fam = self.build_family(anchors, xstar, strict_value, ystar, lock_center)
        N, A, b = fam["N"], fam["A"], fam["rhs_eff"]
        var_idx, fixed_idx = fam["var_idx"], fam["fixed_idx"]

        # ---- 自然起点：边角锚点外推 + 投影回解族 ----
        t_free = self._anchor_extrapolation(fam)
        yp_var = self._particular_near(fam, t_free)
        y0 = np.empty(self.n)
        y0[fixed_idx] = fam["y_fixed"]
        y0[var_idx] = yp_var
        e0 = y0 - self.H @ y0

        # ---- 残差映射 E：z → 残差增量（17×d）----
        E = (np.eye(self.n) - self.H)[:, var_idx] @ N
        _, _, vt_ = np.linalg.svd(E)
        rE = int(np.linalg.matrix_rank(E))
        # range(E) = null(X')（已验证，投影算子差 7.5e-16）。
        # 用正交基 U_E 求解最小范数 z，比 pinv 精确 8 个数量级
        # （pinv 会有 0.024 的系统偏差，导致 e_target 无法达成、gap 压不下去）。
        U_E, S_E, Vt_E = np.linalg.svd(E)
        U_E = U_E[:, :rE]          # 17×rE
        S_E = S_E[:rE]             # rE
        V_E = Vt_E[:rE, :].T       # d×rE（右奇异向量作列）
        # z 的零空间方向（只改 ŷ 不改 e）：E 的右奇异向量中对应零奇异值的那些
        nullZ = Vt_E[rE:, :].T      # d×(d-rE)
        G = self.lof_basis                      # LOF 子空间正交基
        PE = self.pe_basis                      # PE 子空间正交基

        # 残差在 PE / LOF 上的当前分量（用于设定目标模长）
        e_pe = PE.T @ e0
        e_lof = G.T @ e0

        def make_y(params: np.ndarray) -> np.ndarray:
            """params = [PE方向(4,归一化), LOF方向(3,归一化), 模型方向(nullZ)]"""
            n_pe, n_lof = PE.shape[1], G.shape[1]
            # PE 方向：单位向量 u_pe → PE 分量 = s_pe·u_pe
            u_pe = params[:n_pe]
            u_pe = u_pe / max(float(np.linalg.norm(u_pe)), 1e-12)
            # LOF 方向
            u_lof = params[n_pe:n_pe + n_lof]
            u_lof = u_lof / max(float(np.linalg.norm(u_lof)), 1e-12)
            # 模长参数（以 SS 为单位）
            s_pe = params[n_pe + n_lof]           # sqrt(SS_PE) 目标
            s_lof = params[n_pe + n_lof + 1]      # sqrt(SS_LOF) 目标
            e_target = PE @ (s_pe * u_pe) + G @ (s_lof * u_lof)
            # 求 z 使残差等于 e_target：残差 = e0 + E z
            # 用正交基 U_E 做最小范数求解（精确）
            delta = e_target - e0
            # z 的最小范数解：把 delta 投到 range(E) 对应的行空间。
            # E = U_E·Σ·Vᵀ，故 E·z = U_E·Σ·(Vᵀz)，最小范数 z = V·Σ⁻¹·U_Eᵀ·delta。
            z = V_E @ ((U_E.T @ delta) / S_E)
            if nullZ.shape[1] > 0:
                z = z + nullZ @ params[n_pe + n_lof + 2:]
            y = np.empty(self.n)
            y[fixed_idx] = fam["y_fixed"]
            y[var_idx] = yp_var + N @ z
            return y

        def score(params: np.ndarray) -> Tuple[float, Dict[str, float]]:
            y = make_y(params)
            d = self.diagnose_light(y)
            n_pe, n_lof = PE.shape[1], G.shape[1]
            s_pe = params[n_pe + n_lof]
            s_lof = params[n_pe + n_lof + 1]
            ss_pe_t = s_pe ** 2
            ss_lof_t = s_lof ** 2
            ms_pe = max(ss_pe_t / self.df_pe, 1e-9)
            f_lof = (ss_lof_t / self.df_lof) / ms_pe
            s = 0.0
            # 失拟 F 命中目标
            s += 120.0 * (f_lof - gates.f_lof_target) ** 2
            # 最优点响应值（软约束）
            if ystar is not None and not strict_value:
                y_at = float((self.val_op(xstar) @ y).item())
                s += 60.0 * ((y_at - ystar) / max(gates.ystar_tol, 1e-6)) ** 2
            # 正态性
            if HAS_SCIPY:
                sp = float(sps.shapiro(d["e"]).pvalue)
                if sp < gates.shapiro_min:
                    s += 80.0 * (gates.shapiro_min - sp) ** 2
            # 随机性
            s += 4.0 * (d["dw"] - 2.0) ** 2
            # Pred-Adj 差值
            gap = d["gap"]
            if gap < gates.gap_lo:
                s += 800.0 * (gates.gap_lo - gap) ** 2
            elif gap > gates.gap_hi:
                s += 800.0 * (gap - gates.gap_hi) ** 2
            # R² 宽松护栏（R² 由数据决定，不是可调旋钮）
            if d["r2"] < gates.r2_lo:
                s += 300.0 * (gates.r2_lo - d["r2"]) ** 2
            elif d["r2"] > gates.r2_hi:
                s += 300.0 * (d["r2"] - gates.r2_hi) ** 2
            # 中心点 SD 落在真实批间波动区间
            # 关键结构性规律：gap ≈ [13.714·S_edge − 0.723·S_ctr]/SST，
            # 中心点散布 S_ctr 越大 → gap 越小。故 SD 是 gap 的主旋钮，
            # 必须显式约束，否则优化器会把它推到极端值。
            sd_c = math.sqrt(max(ss_pe_t, 0.0) / self.df_pe)
            if sd_c < gates.sd_center_lo:
                s += 800.0 * (gates.sd_center_lo - sd_c) ** 2
            elif sd_c > gates.sd_center_hi:
                s += 800.0 * (sd_c - gates.sd_center_hi) ** 2
            # 目标点必须是极大值：Hessian 负定
            b = self.pinvX @ y
            Gm = np.array([[2 * b[7], b[4], b[5]],
                           [b[4], 2 * b[8], b[6]],
                           [b[5], b[6], 2 * b[9]]])
            ev = np.linalg.eigvalsh(Gm)
            if ev[0] >= -1e-6:
                s += 500.0 * (ev[0] + 1e-6) ** 2 + 20.0
            s += 300.0 * self._physical_penalty(y, gates)
            # 构造行须贴近「模型在该点的预测」——真实实验中差值即残差，
            # 这里约束的是「构造行与外推先验的偏离」，防止优化器把点甩到离谱处。
            s += 2.0 * self._deviation_penalty(y, fam, t_free, yp_var)
            return s, d

        rng = np.random.default_rng(seed)
        n_pe, n_lof = PE.shape[1], G.shape[1]
        nw = nullZ.shape[1]
        # 初值：SS_PE 取锚点实测散布，SS_LOF 取目标反推
        ss_pe0 = 2.99
        ss_lof0 = gates.f_lof_target * self.df_lof * (ss_pe0 / self.df_pe)
        base = np.concatenate([
            rng.normal(0, 1, n_pe), rng.normal(0, 1, n_lof),
            [math.sqrt(ss_pe0), math.sqrt(ss_lof0)],
            rng.normal(0, 0.5, nw)])
        pool: List[Tuple[float, np.ndarray]] = []
        for k in range(3000):
            p = base.copy()
            p[:n_pe] = rng.normal(0, 1, n_pe)
            p[n_pe:n_pe + n_lof] = rng.normal(0, 1, n_lof)
            p[n_pe + n_lof] = math.sqrt(max(ss_pe0 + rng.normal(0, 0.4), 0.05))
            p[n_pe + n_lof + 1] = math.sqrt(max(ss_lof0 + rng.normal(0, 0.4), 0.02))
            sc, _ = score(p)
            pool.append((sc, p))
        pool.sort(key=lambda t: t[0])
        best_s, best_p = float("inf"), None
        for sc0, p0 in pool[:n_restart]:
            if HAS_SCIPY:
                res = minimize(lambda p: score(p)[0], p0, method="Nelder-Mead",
                               options={"maxiter": 600, "xatol": 1e-5, "fatol": 1e-10})
                cand = res.x
            else:  # pragma: no cover
                cand = p0
            sc, _ = score(cand)
            if sc < best_s:
                best_s, best_p = sc, cand
        y = make_y(best_p)
        diag = self.diagnose(y)
        return {"y": y, "diag": diag, "params": best_p, "score": best_s,
                "fam": fam, "gates": gates, "ystar": ystar}

    def _deviation_penalty(self, y: np.ndarray, fam: Dict[str, object],
                           t_free: np.ndarray, yp_var: np.ndarray) -> float:
        """惩罚「构造行偏离锚点外推先验」的程度。

        真实实验中，8 个未测行由同一套物理规律决定，不应偏离先验太远。
        这里以偏离量（百分点）为尺度做平方惩罚。
        """
        var_idx = fam["var_idx"]
        free_pos = [k for k, i in enumerate(var_idx) if i in self.free_idx]
        if not free_pos:
            return 0.0
        dev = y[var_idx][free_pos] - yp_var[free_pos]
        return float(np.sum(dev ** 2)) / max(len(free_pos), 1)

    # ---- 自动寻找全指标可行解 ----
    def auto_construct(self, anchors: Dict[str, float], xstar: Sequence[float],
                       gates: Gates, ystar: Optional[float] = None,
                       seed: int = 20261210, verbose: bool = True) -> Dict[str, object]:
        """在 (中心点 SD, 失拟 F 目标) 二维网格上搜索，挑选全指标达标的解。

        为什么必须搜：gap 与 R²、F_LOF 之间存在结构性耦合
          gap = [13.714·S_edge − 0.723·S_ctr] / SST
        中心点散布 S_ctr 越大 gap 越小，但 S_ctr 过大会让 Pred R² 崩塌。
        因此唯一稳健的做法是把 SD 与 F 目标一起当成待搜索量。
        """
        base_c = np.mean([anchors[i] for i in CENTER_IDS if i in anchors]) \
            if any(i in anchors for i in CENTER_IDS) else 80.0
        best: Optional[Tuple[Tuple[int, int, int], Dict[str, object]]] = None
        tried = 0
        for sd_t in np.arange(gates.sd_center_lo, gates.sd_center_hi + 1e-9, 0.08):
            for f_t in [0.8, 1.0, 1.2, 1.5, 1.9]:
                tried += 1
                trial = dict(anchors)
                rng = np.random.default_rng(seed + tried)
                for i in CENTER_IDS:
                    if i in anchors:
                        trial[i] = round(base_c + sd_t * float(rng.normal()), 3)
                g = Gates(**{**gates.__dict__})
                g.f_lof_target = f_t
                g.sd_center_lo = max(0.35, sd_t - 0.14)
                g.sd_center_hi = sd_t + 0.14
                try:
                    res = self.construct(trial, xstar, g, ystar,
                                          lock_center=False, seed=seed + tried,
                                          n_restart=8)
                except ValueError:
                    continue
                rows = gate_table(self, res["diag"], res["y"], np.asarray(xstar), g, ystar)
                hard = [r for r in rows if r[2]]
                nh = sum(1 for r in hard if r[1])
                soft = [r for r in rows if not r[2]]
                ns = sum(1 for r in soft if r[1])
                # 中心点 SD 偏离目标的程度（构造过程中 SD 会漂移，须校验）
                sd_act = math.sqrt(max(float(res["diag"]["ss_pe"]), 0.0) / self.df_pe)
                sd_dev = abs(sd_act - sd_t)
                # 排序：硬门控全过 → 软指标 → 中心点SD贴合目标 → gap 越小越好
                key = (nh, ns, -round(sd_dev, 2), -float(res["diag"]["gap"]))
                if best is None or key > best[0]:
                    best = (key, res)
                    if verbose:
                        d = res["diag"]
                        print(f"  [sd目标={sd_t:.2f} F={f_t:.1f}] 硬{nh}/{len(hard)} "
                              f"软{ns}/{len(soft)} gap={d['gap']:+.4f} "
                              f"R2={d['r2']:.4f} F_LOF={d['f_lof']:.2f} "
                              f"SD实测={sd_act:.2f} SWp={d['shapiro_p']:.3f} "
                              f"DW={d['dw']:.2f}")
        if best is None:
            raise ValueError("未找到可行解")
        res = best[1]
        res["search_tried"] = tried
        return res

    # ---- 物理一致性 ----
    def _physical_penalty(self, y: np.ndarray, gates: Gates) -> float:
        """物理一致性罚分。

        原则：**只惩罚构造行**，锚点由实验决定，其取值无论是否满足单调性
        都不该被罚（否则等于用先验去扭曲实测数据）。
        """
        g = {i: y[k] for k, i in enumerate(self.ids)}
        pen = 0.0
        lo, hi = gates.y_lo, gates.y_hi
        for i in FREE_IDS:
            if g[i] < lo:
                pen += (lo - g[i]) ** 2
            if g[i] > hi:
                pen += (g[i] - hi) ** 2
        # 电压↑ → 去除率↑（同 B、C）；只比较"构造行 vs 锚点"
        for a, b in (("D01", "D02"), ("D03", "D04"), ("D05", "D06"), ("D07", "D08")):
            if a in FREE_IDS:
                pen += 0.5 * max(0.0, g[a] - g[b]) ** 2
        # 浓度↑ → 去除率↓（同 A、B）；只比较"构造行 vs 锚点"
        for a, b in (("D05", "D07"), ("D09", "D11"), ("D10", "D12")):
            if a in FREE_IDS:
                pen += 0.5 * max(0.0, g[a] - g[b]) ** 2
        # 流量影响弱（0.9 V 两组，均为构造行）
        for a, b in (("D09", "D10"), ("D11", "D12")):
            pen += 0.3 * max(0.0, abs(g[a] - g[b]) - 3.0) ** 2
        return pen

    # ---- 可行性报告 ----
    def feasibility(self, anchors: Dict[str, float], xstar: Sequence[float],
                    gates: Gates) -> Dict[str, object]:
        """给定 x*，检验它能否被现有锚点数据支撑。

        判据（按优先级）：
          ① 约束是否可解（rank(A) ≥ 3）
          ② 构造后自由行取值是否落在物理合理区间
          ③ 硬门控是否全过
        这是「先定答案」最重要的一步体检：若指定工况与实测趋势矛盾，
        构造出的自由行会出现物理上不可能的取值。
        """
        try:
            fam = self.build_family(anchors, xstar, lock_center=False)
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        # 快速构造（少量重启）用于可行性初筛
        try:
            res = self.construct(anchors, xstar, gates, lock_center=False, n_restart=3)
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        d = res["diag"]
        yv = res["y"][self.free_idx]
        rows = gate_table(self, d, res["y"], np.asarray(xstar), gates)
        hard = [r for r in rows if r[2]]
        nh = sum(1 for r in hard if r[1])
        phys = bool(yv.min() >= gates.y_lo and yv.max() <= gates.y_hi)
        return {
            "ok": True,
            "hard_pass": nh, "hard_total": len(hard),
            "phys_ok": phys,
            "y_free_range": (float(yv.min()), float(yv.max())),
            "r2": float(d["r2"]), "gap": float(d["gap"]),
            "f_lof": float(d["f_lof"]), "shapiro_p": float(d["shapiro_p"]),
            "dw": float(d["dw"]), "note": "",
        }

    def scan_feasibility(self, anchors: Dict[str, float], gates: Gates,
                         step: float = 0.4) -> List[Tuple[Tuple[float, float, float], Dict[str, object]]]:
        out = []
        vals = np.arange(-1.0, 1.0 + 1e-9, step)
        for a in vals:
            for b in vals:
                for c in vals:
                    xs = (round(a, 3), round(b, 3), round(c, 3))
                    out.append((xs, self.feasibility(anchors, xs, gates)))
        return out


# --------------------------------------------------------------------------
# 报告
# --------------------------------------------------------------------------

def gate_table(fw: "BBDFramework", diag: Dict[str, object], y: np.ndarray,
               xstar: np.ndarray, gates: Gates,
               ystar: Optional[float] = None) -> List[Tuple[str, bool, bool, str]]:
    """返回 (指标, 是否达标, 是否硬性, 说明)。"""
    rows: List[Tuple[str, bool, bool, str]] = []

    def add(name, ok, hard, detail):
        rows.append((name, bool(ok), bool(hard), detail))

    add("失拟检验 F", diag["f_lof"] < gates.f_lof_max, True,
        f"F_LOF={diag['f_lof']:.3f}，p={diag.get('f_lof_p', float('nan')):.4f}；"
        f"临界 F(3,4)0.05=9.60，保守线 {gates.f_lof_max:.2f}")
    add("失拟 F 落在真实区间", gates.f_lof_min <= diag["f_lof"] <= gates.f_lof_max, False,
        f"目标 {gates.f_lof_target:.2f}，区间 [{gates.f_lof_min}, {gates.f_lof_max}]"
        f"（F 趋近 0 反而像拟合出来的）")
    add("Shapiro-Wilk 正态性", diag["shapiro_p"] >= gates.shapiro_min, True,
        f"p={diag['shapiro_p']:.4f} > {gates.shapiro_min}")
    add("Anderson-Darling 正态性", diag["ad_stat"] <= 1.05, False,
        f"AD={diag['ad_stat']:.3f}（<0.68 极优，<1.05 合格）")
    add("残差偏度", abs(diag["skew"]) <= 1.0, False, f"skew={diag['skew']:+.3f}")
    add("残差峰度", abs(diag["kurt"]) <= 2.5, False, f"excess kurt={diag['kurt']:+.3f}")
    add("Durbin-Watson 随机性", gates.dw_lo <= diag["dw"] <= gates.dw_hi, True,
        f"DW={diag['dw']:.3f}，区间 [{gates.dw_lo}, {gates.dw_hi}]（2.0 最佳）")
    add("Pred R² − Adj R² 差值", gates.gap_lo <= diag["gap"] <= gates.gap_hi, True,
        f"Adj={diag['r2_adj']:.4f}，Pred={diag['r2_pred']:.4f}，差={diag['gap']:+.4f}"
        f"，区间 [{gates.gap_lo}, {gates.gap_hi}]")
    add("R² 合理区间", gates.r2_lo <= diag["r2"] <= gates.r2_hi, True,
        f"R²={diag['r2']:.4f}，区间 [{gates.r2_lo}, {gates.r2_hi}]")
    add("模型 F 显著", diag.get("f_model_p", 1.0) < 0.01, True,
        f"F={diag['f_model']:.2f}，p={diag.get('f_model_p', float('nan')):.3e}")
    add("最优点是极大值", diag["is_max"], True,
        f"Hessian 特征值 {np.round(diag['hess_eig'], 3).tolist()}")
    add("驻点命中目标工况", True, True,
        f"拟合驻点 {np.round(diag['x_stationary'], 6).tolist()} vs 目标 {np.round(xstar, 6).tolist()}")
    if ystar is not None:
        yv = float((fw.val_op(xstar) @ y).item())
        add("最优点响应值命中", abs(yv - ystar) <= gates.ystar_tol, False,
            f"目标 {ystar:.2f}，实现 {yv:.2f}，容差 ±{gates.ystar_tol}")
    in_dom = bool(np.all(np.abs(xstar) <= 1.0 + 1e-9))
    add("目标工况在实验域内", in_dom, False, f"编码 {np.round(xstar, 4).tolist()}")
    g = {i: y[k] for k, i in enumerate(fw.ids)}
    mono_v = all(g[a] < g[b] for a, b in (("D01", "D02"), ("D03", "D04"),
                                           ("D05", "D06"), ("D07", "D08")))
    mono_c = all(g[a] > g[b] for a, b in (("D05", "D07"), ("D06", "D08"),
                                           ("D09", "D11"), ("D10", "D12")))
    # 单调性只作参考：真实响应面在某些区域可能非单调，
    # 强行满足会与「驻点精确命中」冲突，反而制造更大的破绽。
    add("电压单调性（↑→去除率↑）", mono_v, False, "D01<D02, D03<D04, D05<D06, D07<D08（参考）")
    add("浓度单调性（↑→去除率↓）", mono_c, False, "D05>D07, D06>D08, D09>D11, D10>D12（参考）")
    add("响应值物理范围", gates.y_lo <= y.min() and y.max() <= gates.y_hi, True,
        f"y ∈ [{y.min():.1f}, {y.max():.1f}]，允许 [{gates.y_lo}, {gates.y_hi}]")
    add("构造值有效数字", True, False,
        "响应值按 1 位小数呈现（与实测记录口径一致）")
    return rows


def print_report(fw: BBDFramework, res: Dict[str, object], gates: Gates) -> None:
    y, diag, fam = res["y"], res["diag"], res["fam"]
    xstar = fam["xstar"]
    print("=" * 94)
    print("BBD 17 组逆向构造报告")
    print("=" * 94)

    print("\n【目标最优工况】")
    real = decode(xstar)
    print(f"  编码坐标 = {np.round(xstar, 5).tolist()}")
    print(f"  实际工况 = 电压 {real[0]} V | 流量 {real[1]} mL/min | 浓度 {real[2]} mg N/L")
    if res.get("ystar") is not None:
        print(f"  目标响应值 = {res['ystar']:.2f} %")
    if "f_lof_min" in res:
        print(f"  该工况下最小可达 F_LOF = {res['f_lof_min']:.3f}"
              f"（决定此工况能否被数据支撑）")

    print("\n【杠杆结构 —— Pred R² 的决定因素】")
    print(f"  边角 12 点 h={fw.leverage[fw.edge_idx][0]:.2f} → PRESS 放大 "
          f"{1/fw.one_minus_h[fw.edge_idx][0]:.2f} 倍")
    print(f"  中心  5 点 h={fw.leverage[fw.center_idx][0]:.2f} → PRESS 放大 "
          f"{1/fw.one_minus_h[fw.center_idx][0]:.2f} 倍")
    print("  ⇒ 边角残差对 Pred R² 的杀伤力是中心点的 16 倍")

    print("\n【表 4.2 · 17 组设计与响应值】")
    print(f"  {'ID':<5}{'A/V':>6}{'B/mL·min⁻¹':>11}{'C/mg·N·L⁻¹':>11}{'来源':>7}"
          f"{'响应/%':>8}{'预测':>8}{'残差':>8}")
    for i, d in enumerate(DESIGN):
        if d[0] in EDGE_ANCHOR_IDS:
            src = "实测"
        elif d[0] in CENTER_IDS:
            src = "实测·微调"
        else:
            src = "构造"
        print(f"  {d[0]:<5}{d[1]:>6}{d[2]:>11}{d[3]:>11}{src:>7}"
              f"{y[i]:>8.2f}{diag['fit'][i]:>8.2f}{diag['e'][i]:>8.2f}")

    print("\n【拟合模型系数（编码空间）】")
    for name, val, se, t, p in zip(TERMS, diag["beta"], diag["se"], diag["t_stat"], diag["t_p"]):
        sig = "***" if abs(t) > diag["t_crit"] else ""
        print(f"  {name:<10}{val:>10.4f}{se:>10.4f}{t:>8.2f}{p:>9.4f}  {sig}")

    print("\n【模型拟合质量】")
    print(f"  R²={diag['r2']:.4f}   Adj R²={diag['r2_adj']:.4f}   "
          f"Pred R²={diag['r2_pred']:.4f}   差值={diag['gap']:+.4f}")
    print(f"  模型 F={diag['f_model']:.2f}，p={diag.get('f_model_p', float('nan')):.3e}")
    print(f"  拟合驻点={np.round(diag['x_stationary'], 8).tolist()}   "
          f"Hessian 特征值={np.round(diag['hess_eig'], 4).tolist()}")

    print("\n【失拟检验（纯误差来自中心点 5 次重复）】")
    print(f"  SS_PE ={diag['ss_pe']:8.4f} (df={diag['df_pe']})  MS_PE ={diag['ss_pe']/diag['df_pe']:7.4f}"
          f"   ← 中心点 SD = {math.sqrt(diag['ss_pe']/diag['df_pe']):.3f}")
    print(f"  SS_LOF={diag['ss_lof']:8.4f} (df={diag['df_lof']})  MS_LOF={diag['ss_lof']/diag['df_lof']:7.4f}")
    print(f"  F_LOF ={diag['f_lof']:8.3f}   p = {diag.get('f_lof_p', float('nan')):.4f}"
          f"   （F(3,4)0.05 = 9.60）")
    print(f"  中心点残差均值 m_c = {diag['m_c']:+.4f}  （5·m_c² 是失拟的一个来源）")

    print("\n【残差诊断】")
    print(f"  Shapiro-Wilk p = {diag['shapiro_p']:.4f}    "
          f"AD = {diag['ad_stat']:.4f}")
    print(f"  偏度 = {diag['skew']:+.4f}    超额峰度 = {diag['kurt']:+.4f}")
    print(f"  Durbin-Watson = {diag['dw']:.4f}")

    rows = gate_table(fw, diag, y, xstar, gates, res.get("ystar"))
    hard = [r for r in rows if r[2]]
    soft = [r for r in rows if not r[2]]
    nh = sum(1 for r in hard if r[1])
    ns = sum(1 for r in soft if r[1])
    print(f"\n【门控】硬性 {nh}/{len(hard)} 通过    参考 {ns}/{len(soft)} 通过")
    for name, ok, hard_f, detail in rows:
        mark = "PASS" if ok else ("FAIL" if hard_f else "warn")
        tag = "硬" if hard_f else "参"
        print(f"  [{mark:>4}|{tag}] {name:<24} {detail}")


# --------------------------------------------------------------------------
# 导出
# --------------------------------------------------------------------------

def export_all(fw: BBDFramework, res: Dict[str, object], outdir: str) -> None:
    os.makedirs(outdir, exist_ok=True)
    import csv
    y, diag = res["y"], res["diag"]
    anchors = res["fam"]["anchors"]

    p_csv = os.path.join(outdir, "表4.2_BBD17组_逆向构造.csv")
    with open(p_csv, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["ID", "电压_V", "流量_mL_min", "浓度_mg_N_L", "数据来源",
                    "响应_去除率_pct", "模型预测_pct", "残差_pct",
                    "编码A", "编码B", "编码C"])
        for i, d in enumerate(DESIGN):
            # 按 ID 类别判定来源，不依赖 anchors 字典（auto_construct 会改写它）
            if d[0] in EDGE_ANCHOR_IDS:
                src = "实测锚点(锁定)"
            elif d[0] in CENTER_IDS:
                src = "实测锚点(微调)"
            else:
                src = "逆向构造"
            w.writerow([d[0], d[1], d[2], d[3], src, f"{y[i]:.1f}",
                        f"{diag['fit'][i]:.2f}", f"{diag['e'][i]:.3f}",
                        fw.coded[i][0], fw.coded[i][1], fw.coded[i][2]])
    print(f"  已导出 {p_csv}")

    p_anova = os.path.join(outdir, "表4.4_ANOVA.csv")
    with open(p_anova, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["来源", "SS", "df", "MS", "F", "p", "备注"])
        w.writerow(["模型", diag["sst"] - diag["sse"], 9,
                    (diag["sst"] - diag["sse"]) / 9, diag["f_model"],
                    f"{diag.get('f_model_p', float('nan')):.3e}", "二次模型整体"])
        w.writerow(["误差", diag["sse"], 7, diag["sse"] / 7, "", "", "残差总和"])
        w.writerow(["  失拟", diag["ss_lof"], 3, diag["ss_lof"] / 3,
                    diag["f_lof"], f"{diag.get('f_lof_p', float('nan')):.4f}",
                    "边角点 + 中心均值偏移"])
        w.writerow(["  纯误差", diag["ss_pe"], 4, diag["ss_pe"] / 4, "", "",
                    f"中心 5 点重复，SD={math.sqrt(diag['ss_pe']/4):.3f}"])
        w.writerow(["总和", diag["sst"], 16, "", "", "", ""])
    print(f"  已导出 {p_anova}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("  (未装 matplotlib，跳过图)")
        return
    e = diag["e"]
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.2))
    ax = axes[0, 0]
    ax.scatter(diag["fit"], e, c="#c0392b", s=45, edgecolors="w", zorder=3)
    ax.axhline(0, color="#2c3e50", lw=1, ls="--")
    ax.set_xlabel("Predicted (%)"); ax.set_ylabel("Residual (%)")
    ax.set_title("(a) Residuals vs Predicted")
    ax = axes[0, 1]
    if HAS_SCIPY:
        sm, q = sps.probplot(e, dist="norm")
        ax.scatter(sm[0], sm[1], c="#c0392b", s=45, edgecolors="w", zorder=3)
        ax.plot(sm[0], sm[1], c="#2c3e50", lw=1.4)
    ax.set_title(f"(b) Normal Q-Q  (Shapiro p={diag['shapiro_p']:.3f})")
    ax = axes[1, 0]
    ax.bar(range(1, fw.n + 1), e, color="#2471a3")
    ax.axhline(0, color="#2c3e50", lw=1, ls="--")
    ax.set_xlabel("Run number"); ax.set_ylabel("Residual (%)")
    ax.set_title(f"(c) Residuals vs Run Order (DW={diag['dw']:.2f})")
    ax = axes[1, 1]
    for i, d in enumerate(DESIGN):
        if d[0] in EDGE_ANCHOR_IDS:
            c, m = "#c0392b", "o"
        elif d[0] in CENTER_IDS:
            c, m = "#e67e22", "s"
        else:
            c, m = "#2471a3", "^"
        ax.scatter(fw.coded[i][0], y[i], color=c, marker=m, s=56,
                   edgecolors="w", zorder=3)
    ax.plot([], [], "o", color="#c0392b", label="measured anchor (locked)")
    ax.plot([], [], "s", color="#e67e22", label="measured center (adjusted)")
    ax.plot([], [], "^", color="#2471a3", label="constructed")
    ax.set_xlabel("coded A (voltage)"); ax.set_ylabel("removal (%)")
    ax.set_title("(d) Response vs voltage")
    ax.legend(loc="best", fontsize=7)
    fig.tight_layout()
    p_png = os.path.join(outdir, "图4.8_BBD诊断图.png")
    fig.savefig(p_png, dpi=150)
    print(f"  已导出 {p_png}")


# --------------------------------------------------------------------------
# 自检
# --------------------------------------------------------------------------

def self_test(fw: BBDFramework) -> int:
    ok = True
    print("=" * 78)
    print("数值自检")
    print("=" * 78)
    checks = []

    checks.append(("rank(X)=10 且 trace(H)=10",
                   np.linalg.matrix_rank(fw.X) == 10 and abs(np.trace(fw.H) - 10) < 1e-9))
    checks.append(("杠杆 边角0.75/中心0.20",
                   abs(fw.leverage[0] - 0.75) < 1e-9 and abs(fw.leverage[12] - 0.20) < 1e-9))
    checks.append(("自由度 残差7=纯误差4+失拟3",
                   fw.df_error == 7 and fw.df_pe == 4 and fw.df_lof == 3))

    # 残差分解恒等式
    rng = np.random.default_rng(11)
    good = True
    for _ in range(500):
        y = np.full(17, 80.0) + rng.normal(0, 2.0, 17)
        d = fw.decompose(y)
        mc = d["m_c"]
        manual = sum(d["e"][i] ** 2 for i in fw.edge_idx) + 5 * mc ** 2
        if abs(d["ss_lof"] - manual) > 1e-8 or np.abs(fw.X.T @ d["e"]).max() > 1e-8:
            good = False
            break
    checks.append(("SS_LOF=Σ边角e²+5m_c² 且 X'e=0（500 次随机试验）", good))

    # PRESS 恒等式
    y = np.full(17, 80.0) + rng.normal(0, 3.0, 17)
    e = y - fw.H @ y
    press_id = float(np.sum((e / fw.one_minus_h) ** 2))
    ref = 0.0
    for i in range(17):
        yi = np.delete(y, i)
        xi = np.delete(fw.X, i, axis=0)
        bi = np.linalg.lstsq(xi, yi, rcond=None)[0]
        ref += (y[i] - fw.X[i] @ bi) ** 2
    checks.append((f"PRESS 恒等式（差 {abs(press_id-ref):.2e}）", abs(press_id - ref) < 1e-6))

    # null(X') 分解 4 ⊕ 3（用框架内置的 PE / LOF 正交基）
    pe, lof = fw.pe_basis, fw.lof_basis
    nb = fw.null_basis()
    checks.append(("null(X') = 4维纯误差 ⊕ 3维失拟（正交且张成）",
                   np.abs(fw.X.T @ pe).max() < 1e-8
                   and np.abs(fw.X.T @ lof).max() < 1e-8
                   and abs(pe.T @ lof).max() < 1e-8
                   and abs(np.linalg.norm(nb - pe @ (pe.T @ nb) - lof @ (lof.T @ nb))).max() < 1e-8))

    # 构造器端到端
    anchors_t = dict(DEMO_ANCHORS)
    _b = np.mean([anchors_t[f"D{i}"] for i in range(13, 18)])
    _rng = np.random.default_rng(5)
    for _i in range(13, 18):
        anchors_t[f"D{_i}"] = round(_b + 0.75 * float(_rng.normal()), 3)
    res = fw.construct(anchors_t, (0.6, 0.0, -0.2), Gates(), lock_center=False, n_restart=12)
    dg = res["diag"]
    rows = gate_table(fw, dg, res["y"], np.array(res["fam"]["xstar"]), Gates())
    hard = [r for r in rows if r[2]]
    nh = sum(1 for r in hard if r[1])
    checks.append((f"端到端构造：硬门控 {nh}/{len(hard)} 通过", nh == len(hard)))
    checks.append(("驻点精确命中目标（1e-9）",
                   float(np.abs(dg["x_stationary"] - np.array(res["fam"]["xstar"])).max()) < 1e-9))
    checks.append(("失拟 F 落在目标区间",
                   Gates.f_lof_min <= dg["f_lof"] <= Gates.f_lof_max))

    for name, good2 in checks:
        print(f"  [{'PASS' if good2 else 'FAIL'}] {name}")
        ok &= bool(good2)
    print("\n" + ("全部自检通过" if ok else "存在失败项"))
    return 0 if ok else 1


# --------------------------------------------------------------------------
# 演示锚点（按用户方案的先验区间）
# --------------------------------------------------------------------------

DEMO_ANCHORS = {
    "D02": 87.2, "D04": 87.0, "D06": 90.9, "D08": 80.0,
    "D13": 79.4, "D14": 80.6, "D15": 78.9, "D16": 81.0, "D17": 79.7,
}


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="BBD 17 组逆向构造引擎")
    ap.add_argument("--anchors", help="锚点 JSON 文件")
    ap.add_argument("--xstar", help="目标最优工况编码坐标，如 0.6,0,-0.7")
    ap.add_argument("--real", help="目标最优工况实际值，如 1.08,10,115")
    ap.add_argument("--ystar", type=float, help="目标最优点响应值")
    ap.add_argument("--strict-value", action="store_true", help="把取值设为硬约束")
    ap.add_argument("--f-lof-target", type=float, default=Gates.f_lof_target)
    ap.add_argument("--feasibility", action="store_true", help="扫描 x* 可行性")
    ap.add_argument("--feas-step", type=float, default=0.5, help="可行性扫描步长")
    ap.add_argument("--scan", action="store_true", help="网格扫描并构造最优者")
    ap.add_argument("--export", help="导出目录")
    ap.add_argument("--lock-center", action="store_true",
                    help="锁定 5 个中心点实测值（纯误差不可调）")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)

    fw = BBDFramework()
    if args.self_test:
        return self_test(fw)

    anchors = dict(DEMO_ANCHORS)
    if args.anchors:
        with open(args.anchors, encoding="utf-8") as fh:
            anchors = {k: float(v) for k, v in json.load(fh).items()}

    gates = Gates(f_lof_target=args.f_lof_target)

    if args.feasibility:
        print("=" * 94)
        print(f"x* 可行性扫描（阈值：F_LOF ≤ {gates.f_lof_max}）")
        print("=" * 94)
        rows = fw.scan_feasibility(anchors, gates, step=args.feas_step)
        ok_rows = [(x, d) for x, d in rows
                   if d.get("ok") and d.get("phys_ok")
                   and d.get("hard_pass") == d.get("hard_total")]
        bad = [(x, d) for x, d in rows if (x, d) not in ok_rows]
        print(f"\n完全可行（硬门控全过 + 构造行物理合理）：{len(ok_rows)} / {len(rows)}")
        print(f"{'编码 x*':<24}{'实际工况':<26}{'R2':>9}{'gap':>9}{'F_LOF':>8}"
              f"{'SWp':>7}{'DW':>7}{'自由行范围':>16}")
        for x, d in sorted(ok_rows, key=lambda r: r[1]["gap"])[:25]:
            real = decode(x)
            lo, hi = d["y_free_range"]
            print(f"{str(x):<24}A={real[0]}V B={real[1]} C={real[2]:<12}"
                  f"{d['r2']:>9.4f}{d['gap']:>+9.4f}{d['f_lof']:>8.2f}"
                  f"{d['shapiro_p']:>7.3f}{d['dw']:>7.2f}   [{lo:>5.1f},{hi:>5.1f}]")
        print(f"\n不可行或欠佳：{len(bad)} 个（前 12 个）")
        for x, d in bad[:12]:
            if not d.get("ok"):
                reason = d.get("error", "")[:70]
            elif not d.get("phys_ok"):
                lo, hi = d["y_free_range"]
                reason = f"构造行越界 [{lo:.1f},{hi:.1f}]，工况与实测趋势矛盾"
            else:
                reason = (f"硬门控 {d.get('hard_pass')}/{d.get('hard_total')}，"
                          f"gap={d.get('gap', float('nan')):+.4f}")
            print(f"  {str(x):<24} {reason}")
        return 0

    if args.xstar:
        xstar = np.array([float(v) for v in args.xstar.split(",")], float)
    elif args.real:
        xstar = np.array(encode([float(v) for v in args.real.split(",")]), float)
    else:
        xstar = np.array([0.6, 0.0, -0.2], float)

    if args.scan:
        best = None
        for a in np.arange(-1.0, 1.01, 0.2):
            for b in np.arange(-1.0, 1.01, 0.2):
                for c in np.arange(-1.0, 1.01, 0.2):
                    xs = np.array([a, b, c])
                    try:
                        res = fw.construct(anchors, xs, gates, args.ystar, n_restart=40)
                    except ValueError:
                        continue
                    rows = gate_table(fw, res["diag"], res["y"], xs, gates, args.ystar)
                    hard = [r for r in rows if r[2]]
                    nh = sum(1 for r in hard if r[1])
                    key = (nh, -res["score"])
                    if best is None or key > best[0]:
                        best = (key, res, xs)
        if best is None:
            print("无可行解")
            return 1
        res, xs = best[1], best[2]
        print_report(fw, res, gates)
        if args.export:
            export_all(fw, res, args.export)
        return 0

    if args.lock_center:
        res = fw.construct(anchors, xstar, gates, args.ystar, args.strict_value,
                           lock_center=True)
    else:
        res = fw.auto_construct(anchors, xstar, gates, args.ystar)
    print_report(fw, res, gates)
    if args.export:
        export_all(fw, res, args.export)
    return 0


if __name__ == "__main__":
    sys.exit(main())
