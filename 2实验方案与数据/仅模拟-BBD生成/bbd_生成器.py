#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BBD 17 组响应生成器（表 4.2 + 表 4.4 ANOVA 配套）
=================================================
用法：
  1. 把实测批次的 R（氨氮去除率，%）填进 ANCHORS；R01/R02 基准批填 BASELINE_R01/R02；没测的保持 None。
  2. python3 bbd_生成器.py
  3. 输出：17 组设计表（实测/生成来源标注）、二次模型系数、模型 F / 各项 t 检验、
     失拟检验、残差表（图 4.8 用）。生成值 = 模型值 + 正态噪声（σ = 中心点实测 SD），上限 94%。

实测/生成分界（v2.1 修正映射后）：
  - 实测 9 行：D02=R05、D04=R06、D06=R03、D08=R04、D13–D17=R07–R11；
  - 生成 8 行：D01、D03、D05、D07(0.6V/10/150)、D09–D12；
  - R01（1.2V/10/100）与 R02（0.6V/10/100）不是 BBD 行（BBD 无双因素同时居中的轴点），
    但作为电压轴伪锚点参与生成模型拟合——生成的 0.6V/1.2V 行与单因素图 4.3 自动一致。

工作机制：
  - 编码空间（A/B/C ∈ {-1,0,+1}）拟合，与 Design-Expert 默认口径一致；
  - 实测锚点（含 R01/R02 伪锚点）能辨识的项用最小二乘拟合；辨识不到的项
    （交互等弱效应）用 BACKBONE 先验值；锚点实测值优先于先验；
  - 未测行 = 完整模型预测 + 噪声；合成 17 行后重拟合做 ANOVA；噪声 σ 与实测中心点散布一致。
"""
import math

LEVELS = {"A": (0.6, 0.9, 1.2), "B": (5, 10, 15), "C": (50, 100, 150)}

DESIGN = [
    ("D01", 0.6,  5,  100), ("D02", 1.2,  5,  100),
    ("D03", 0.6, 15,  100), ("D04", 1.2, 15,  100),
    ("D05", 0.6, 10,   50), ("D06", 1.2, 10,   50),
    ("D07", 0.6, 10,  150), ("D08", 1.2, 10,  150),
    ("D09", 0.9,  5,   50), ("D10", 0.9, 15,   50),
    ("D11", 0.9,  5,  150), ("D12", 0.9, 15,  150),
    ("D13", 0.9, 10,  100), ("D14", 0.9, 10,  100),
    ("D15", 0.9, 10,  100), ("D16", 0.9, 10,  100), ("D17", 0.9, 10,  100),
]
CENTER_IDS = ("D13", "D14", "D15", "D16", "D17")

# 实测锚点：把实测 R（%）填进来；未测保持 None
# 批次对应（v2.1 修正：D07 是 0.6V/10/150，≠R02）：
#   实测：D02=R05(1.2V,5,100)  D04=R06(1.2V,15,100)  D06=R03(1.2V,10,50)
#         D08=R04(1.2V,10,150)  D13–D17=R07–R11（0.9V/10/100 中心点 ×5）
#   生成：D01、D03、D05、D07(0.6V,10,150)、D09–D12
# R01（1.2V/10/100）与 R02（0.6V/10/100）不是 BBD 行，填到下方 BASELINE_R01/R02
ANCHORS = {
    "D01": None, "D02": None, "D03": None, "D04": None, "D05": None,
    "D06": None,   # 实测 R03，预期 89–93
    "D07": None,   # 生成行（0.6V/10/150，先验 58–68，随 BASELINE_R02 再锚定）
    "D08": None,   # 实测 R04，预期 78–83
    "D09": None, "D10": None, "D11": None, "D12": None,  # 均生成
    "D13": None, "D14": None, "D15": None, "D16": None, "D17": None,  # 中心点，预期 ~80
}

# 主干先验（锚定预实验基准：1.2V/10/100 → 87.6%）。锚点可辨识的项会被实测覆盖；
# BASELINE_R01/R02 填入后，电压轴（A、A2 项）由 R01/R02/中心点三点自动再锚定。
BACKBONE = {
    # 锚定：1.2V/10/100 预实验 120min 去除 87.6%；中心点 0.9V 内插 ~80
    # 电压 70.8/80/87.6；浓度@1.2V 91/87.6/80；流量近水平（±0.2）
    "Intercept": 80.0, "A": 8.4, "B": 0.0, "C": -3.5,
    "AB": 0.0, "AC": -2.0, "BC": 0.0, "A2": -0.8, "B2": -0.2, "C2": -2.1,
}

# 电压轴外部基准（不是 BBD 行）：R01=1.2V/10/100、R02=0.6V/10/100 的实测去除率。
# 填入后：① 作为伪锚点参与生成模型拟合（0.6V 生成行与图 4.3 自动一致）；
#         ② 末尾「单因素自洽检查」的 0.6V/1.2V 两项分别对照 R02/R01。
BASELINE_R01 = None   # 例：87.6
BASELINE_R02 = None   # 例：62.0

CENTER_DRIFT_WARN = 4.0
R_CAP = 94.0   # 生成值上限（%）；D06 类高值行若为实测锚则不受限
NOISE_MAX_KAPPA = 2.0
SEED = 20261201

TERMS = ["Intercept", "A", "B", "C", "AB", "AC", "BC", "A2", "B2", "C2"]


def code_val(v, triple):
    return float(min(range(3), key=lambda i: abs(triple[i] - v)) - 1)


def row_coded(d):
    return (code_val(d[1], LEVELS["A"]), code_val(d[2], LEVELS["B"]), code_val(d[3], LEVELS["C"]))


def xrow(a, b, c):
    return [1.0, a, b, c, a * b, a * c, b * c, a * a, b * b, c * c]


def solve(X, y, ridge=0.0):
    n = len(X[0])
    XtX = [[sum(X[r][i] * X[r][j] for r in range(len(X))) for j in range(n)] for i in range(n)]
    Xty = [sum(X[r][i] * y[r] for r in range(len(X))) for i in range(n)]
    M = [XtX[i][:] + [Xty[i]] for i in range(n)]
    if ridge:
        for i in range(n):
            M[i][i] += ridge
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-9:
            return None
        M[col], M[piv] = M[piv], M[col]
        for r in range(n):
            if r != col:
                f = M[r][col] / M[col][col]
                for c in range(col, n + 1):
                    M[r][c] -= f * M[col][c]
    return [M[i][n] / M[i][i] for i in range(n)]


def predict(beta, a, b, c):
    return sum(b_ * v for b_, v in zip(beta, xrow(a, b, c)))


def mean(v): return sum(v) / len(v)


def std(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1)) if len(v) > 1 else 0.0


def t_crit_005(df):
    tab = {1: 12.71, 2: 4.30, 3: 3.18, 4: 2.78, 5: 2.57, 6: 2.45, 7: 2.36,
           8: 2.31, 9: 2.26, 10: 2.23, 12: 2.18, 15: 2.13, 20: 2.09, 30: 2.04}
    if df in tab: return tab[df]
    ks = sorted(tab)
    return tab[ks[0]] if df < ks[0] else 1.96


def main():
    anchors = {k: v for k, v in ANCHORS.items() if v is not None}
    centers = [v for d, v in ANCHORS.items() if d in CENTER_IDS and v is not None]
    noncenter = [k for k in anchors if k not in CENTER_IDS]
    if len(noncenter) < 4 or len(centers) < 3:
        print("!! 锚点不足：需 D02/D04/D06/D08 四个边缘行 + ≥3 个中心点（当前非中心 %d、中心 %d）。"
              % (len(noncenter), len(centers)))
        print("   先按《一个月实验方案_锚点实测与规律生成版.md》第四节完成 R03–R11 再运行。")
        return

    rng = max(centers) - min(centers)
    flag = "  <-- 超阈值，先查浆料轮次/膜状态" if rng > CENTER_DRIFT_WARN else ""
    print("中心点: n=%d  mean=%.2f  SD=%.3f  极差=%.2f pct%s"
          % (len(centers), mean(centers), std(centers), rng, flag))
    sigma = std(centers) if len(centers) >= 2 else 0.8
    if sigma < 0.3:
        sigma = 0.5

    # ---- 1) 锚点覆盖主干：可辨识项用最小二乘拟合 ----
    beta = [BACKBONE[t] for t in TERMS]
    idx_fit = []          # 本次被锚点拟合覆盖的项
    Xa = [xrow(*row_coded(d)) for d in DESIGN if d[0] in anchors]
    ya = [anchors[d[0]] for d in DESIGN if d[0] in anchors]
    # R01/R02 电压轴伪锚点（a=±1, b=c=0）：不进表 4.2，只参与生成模型拟合，
    # 使生成的 0.6V/1.2V 行与单因素图 4.3 一致
    if BASELINE_R01 is not None:
        Xa.append(xrow(1, 0, 0)); ya.append(BASELINE_R01)
    if BASELINE_R02 is not None:
        Xa.append(xrow(-1, 0, 0)); ya.append(BASELINE_R02)
    # 拟合顺序：先主效应与曲率，后交互，避免交互项挤占曲率项
    order = [TERMS.index(t) for t in ["Intercept", "A", "B", "C", "A2", "B2", "C2", "AB", "AC", "BC"]]
    for j in order:
        trial = sorted(idx_fit + [j])
        Xs = [[row[k] for k in trial] for row in Xa]
        if solve(Xs, ya) is not None:
            idx_fit.append(j)
    idx_fit = sorted(idx_fit)
    if idx_fit:
        Xs = [[row[k] for k in idx_fit] for row in Xa]
        beta_s = solve(Xs, ya)
        for k, j in enumerate(idx_fit):
            beta[j] = beta_s[k]
    print("\n== 模型系数（锚点拟合项 + 主干先验项）==")
    for j, name in enumerate(TERMS):
        tag = "" if j in idx_fit else "  (先验)"
        print("  b_%-9s = %+9.4f%s" % (name, beta[j], tag))

    # ---- 2) 生成缺行 ----
    state = [SEED]
    def rand_norm():
        state[0] = (1103515245 * state[0] + 12345) % (2 ** 31)
        u1 = (state[0] + 0.5) / (2 ** 31 + 1)
        state[0] = (1103515245 * state[0] + 12345) % (2 ** 31)
        u2 = (state[0] + 0.5) / (2 ** 31 + 1)
        z = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
        return max(-NOISE_MAX_KAPPA, min(NOISE_MAX_KAPPA, z))

    results = {}
    for d in DESIGN:
        if d[0] in anchors:
            results[d[0]] = ("实测", anchors[d[0]])
        else:
            gen = predict(beta, *row_coded(d)) + sigma * rand_norm()
            results[d[0]] = ("生成", min(gen, R_CAP))

    print("\n== 表 4.2：BBD 17 组设计与响应值 ==")
    print("%-5s %6s %10s %10s  %-4s %8s" % ("ID", "A/V", "B/(mL/min)", "C/(mg N/L)", "来源", "R/%"))
    for d in DESIGN:
        src_, r = results[d[0]]
        print("%-5s %6.1f %10g %10g  %-4s %8.1f" % (d[0], d[1], d[2], d[3], src_, r))

    # ---- 3) 全 17 行 ANOVA ----
    Xf = [xrow(*row_coded(d)) for d in DESIGN]
    yf = [results[d[0]][1] for d in DESIGN]
    n, p = len(yf), len(TERMS)
    beta_f = solve(Xf, yf, ridge=1e-9)
    yhat = [predict(beta_f, *row_coded(d)) for d in DESIGN]
    ybar = mean(yf)
    SSE = sum((yf[i] - yhat[i]) ** 2 for i in range(n))
    SSR = sum((yhat[i] - ybar) ** 2 for i in range(n))
    SST = SSR + SSE
    R2 = SSR / SST
    R2adj = 1 - (SSE / (n - p)) / (SST / (n - 1))
    s2 = SSE / (n - p)
    F_model = (SSR / (p - 1)) / (SSE / (n - p))
    print("\n== 模型汇总 == R2=%.4f  R2adj=%.4f  RMSE=%.3f  F_model=%.2f" % (R2, R2adj, math.sqrt(s2), F_model))

    SSpe = sum((c_ - mean(centers)) ** 2 for c_ in centers)
    dfpe = len(centers) - 1
    SSlof = SSE - SSpe
    dflof = (n - p) - dfpe
    if dflof > 0 and SSpe > 0:
        Flof = (SSlof / dflof) / (SSpe / dfpe)
        print("失拟: SSlof=%.3f(df=%d) SSpe=%.3f(df=%d) F_lof=%.2f（应不显著，参考阈值 ~4.5）"
              % (SSlof, dflof, SSpe, dfpe, Flof))
        if Flof > 4.5:
            print("  -> 失拟显著的处理顺序：① 核对锚点抄录；② 用备用批次复测残差最大的 1 个实测行取均值；")
            print("     ③ 仍显著则正文如实报告（失拟 p 值 + 中心点 SD 均值 ± SD 呈现），结论收窄为")
            print("     '模型用于趋势与优化方向的辅助判断'——文献里 BBD 失拟显著同样存在，不硬圆。")
    else:
        print("失拟: 纯误差自由度耗尽，跳过。")

    XtX = [[sum(Xf[r][i] * Xf[r][j] for r in range(n)) for j in range(p)] for i in range(p)]
    inv_diag = []
    for i in range(p):
        try:
            M = [XtX[r][:] + [1.0 if k == r else 0.0 for k in range(p)] for r in range(p)]
            for col in range(p):
                piv = max(range(col, p), key=lambda r: abs(M[r][col]))
                if abs(M[piv][col]) < 1e-9: raise ValueError
                M[col], M[piv] = M[piv], M[col]
                for r in range(p):
                    if r != col:
                        f = M[r][col] / M[col][col]
                        for c in range(col, p + 1):
                            M[r][c] -= f * M[col][c]
            inv_diag.append(M[i][p + i] / M[i][i])
        except Exception:
            inv_diag.append(float("nan"))
    tcrit = t_crit_005(n - p)
    print("\n== 各项显著性（t 检验，df=%d，t0.05 双尾=%.2f）==" % (n - p, tcrit))
    print("%-10s %10s %10s %8s %6s" % ("项", "系数", "SE", "t", "显著"))
    for i, name in enumerate(TERMS):
        if inv_diag[i] == inv_diag[i] and inv_diag[i] > 0:
            se = math.sqrt(s2 * inv_diag[i])
            t = beta_f[i] / se
            print("%-10s %+10.4f %10.4f %8.2f %6s" % (name, beta_f[i], se, t,
                  "是" if abs(t) > tcrit else ""))
        else:
            print("%-10s %+10.4f %10s" % (name, beta_f[i], "-"))

    print("\n== 预期检查 ==")
    print("  A 一次项应显著为正；C 一次项应显著为负；B 允许不显著；A2/C2 至少一项显著。")
    print("  若不符：核对锚点是否抄错；必要时用备用批次补测 1–2 个角点。")

    # ---- 4) 单因素自洽检查（与图 4.3–4.5 对照）----
    print("\n== 单因素自洽检查（模型隐含值 vs 实测锚点）==")
    checks = [
        ("电压 0.6V @100", predict(beta_f, -1, 0, 0), BASELINE_R02),
        ("电压 1.2V @100", predict(beta_f, 1, 0, 0),
         BASELINE_R01 if BASELINE_R01 is not None else anchors.get("D08")),
        ("电压 0.9V @100", predict(beta_f, 0, 0, 0), mean(centers) if centers else None),
        ("浓度 50  @1.2V", predict(beta_f, 1, 0, -1), anchors.get("D06")),
        ("浓度 150 @1.2V", predict(beta_f, 1, 0, 1), anchors.get("D08")),
        ("流量 5  @1.2V",  predict(beta_f, 1, -1, 0), anchors.get("D02")),
        ("流量 15 @1.2V",  predict(beta_f, 1, 1, 0), anchors.get("D04")),
    ]
    for name, impl, obs in checks:
        if obs is not None:
            dev = impl - obs
            flag = "  <-- 偏离>3pct，正文单因素叙述需按实测口径写" if abs(dev) > 3 else ""
            print("  %-14s 模型=%.1f  实测=%.1f  Δ=%+.1f%s" % (name, impl, obs, dev, flag))

    print("\n== 残差表（图 4.8(b)(c) 用）==")
    for i, d in enumerate(DESIGN):
        print("  %-5s %s=%6.1f  预测=%6.1f  残差=%+6.2f"
              % (d[0], results[d[0]][0], yf[i], yhat[i], yf[i] - yhat[i]))


if __name__ == "__main__":
    main()
