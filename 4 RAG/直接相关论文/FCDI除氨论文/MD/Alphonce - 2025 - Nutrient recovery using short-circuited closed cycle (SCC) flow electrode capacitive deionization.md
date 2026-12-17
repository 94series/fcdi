<!-- page 1 -->
Environmental Processes (2025) 12:33 https://doi.org/10.1007/s40710-025-00770-6 

**<mark>RESEARCH</mark>** 



# **Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC) Flow Electrode Capacitive Deionization** 

### **Furaha N. Alphonce**<sup>**1**</sup> **· Salil Mathew**<sup>**1**</sup> **· Hassan G. Gomaa**<sup>**1**</sup> **· Madhumita B. Ray**<sup>**1**</sup> 

Received: 30 December 2024 / Accepted: 16 April 2025 / Published online: 8 May 2025 © The Author(s), under exclusive licence to Springer Nature Switzerland AG 2025 

### **Abstract** 

Recovery of clean water and valuable nutrients from wastewater was investigated using a flow electrode capacitive deionization (FCDI) process operated in short-circuited closed cycle (SCC) mode. Orthophosphate was selected as a model nutrient, and its removal and recovery were studied using carbon black (CB) and activated carbon (AC) as flow electrode. A narrowchannel crossflow reactor equipped with ion exchange membranes (IEMs) and turbulence-promoting netting was used for the investigation. The flow electrode materials were characterized using Brunner-Emmett-Teller (BET), Scanning Electron Microscope coupled with Energy Dispersive X-ray (SEM/EDX), X-Ray Diffraction (XRD), and X-Ray Photoelectron Spectroscopy (XPS). The effects of applied voltage, flow rate, flow electrode loading, and initial pH and feed concentration were systematically studied. A mathematical model was developed to predict the time-dependent phosphate concentration, demonstrating a strong correlation with the experimental data. Additionally, parameter optimization using Response Surface Methodology (RSM) revealed that applied voltage and initial pH significantly influenced phosphate removal, while physisorption was negligible compared to electrosorption. Close to ~92% phosphate removal efficiency was achieved using CB as flow electrode compared to ~80% for AC under the same operating conditions. These findings highlight the potential of FCDI with CBbased flow electrodes for effective wastewater treatment and nutrient recovery. 

### **Highlights** 

- FCDI was used to recover clean water and nutrients from wastewater. 

- Electrosorption was the dominant phosphate removal mechanism. 

- Applied voltage and initial pH significantly influenced phosphate removal. 

- Carbon black flow electrode achieved ~92% phosphate removal. 

- Activated carbon flow electrode achieved lower (~80%) phosphate removal. 

**Keywords** Flow electrode capacitive deionization · Carbon black · Activated carbon · Phosphate removal · Removal and recovery · Response surface methodology · Optimization 

> * Hassan G. Gomaa 

> hgomaa@uwo.ca 

> * Madhumita B. Ray mbhowmic@uwo.ca 

> 1 Department of Chemical and Biochemical Engineering, University of Western Ontario (UWO), London, ON N6 A5B9, Canada 

Vol.:(0123456789)

<!-- page 2 -->
F. N. Alphonce et al. 

**33** Page 2 of 25 

## **1 Introduction** 

Decline in natural resources together with shortage of clean water supplies pose serious challenges to human health and the ecosystems, which made it necessary to develop sustainable approaches for treatment of contaminated streams for recovery of both clean water as well as valuable materials. For example, municipal and agricultural wastewater, if discharged untreated, have significant amount of nutrients in the form of nitrogen and phosphorus which, besides being valuable elements, can cause environmental problems such as eutrophication (Wang et al. 2024). An optimum treatment strategy in this case should aim not only on mitigating the negative impact of discharging such untreated streams to the environment, but also on recovering clean water and valuable nitrogen and phosphorus nutrients from it (Assad et al. 2020). This approach would then enhance the clean water supply as well as contribute to resolving the problem of increasing fertilizer demand (Georg et al. 2023). Among the promising technologies that have gained attention recently in this field are electrochemical methods such as capacitive deionization (CDI). They offer several advantages over conventional approaches such as adsorption, chemical precipitation, and membrane processes. While adsorption process requires frequent regeneration of adsorbent, cost of chemical and volume of sludge are limitations of chemical precipitation. Similarly, pressure-driven membrane processes have high energy demands (Zhang et al. 2021). With minimal chemical input and lower material replacement costs, electrochemical systems provide a more sustainable, costeffective solution with reduced environmental impact while enabling cleaner water production and nutrient recovery (Askari et al. 2024). In CDI, the charged ions are removed from the medium under the effect of the electrical field during the charging step which is then followed by the discharging step in which the ions are released into concentrate stream for recovery (Al-Rajabi et al. 2024). Different configurations of CDI systems have been investigated including conventional CDI (also known as “flow-by-CDI”) and membrane CDI (MCDI) (Luo et al. 2020). Both configurations, however, suffer from some drawbacks including complex assembly, intermittent desalination and limited ion removal. To mitigate some of these limitations, flow electrode capacitive deionization (FCDI) configuration was proposed in which a suspended conductive material such as activated carbon (AC) or carbon black (CB) is used as a _flow electrode_ instead of the fixed electrode design typically used in conventional CDI systems. In this configuration, the ions in the feed are gradually transferred to the flow electrode where it becomes concentrated, thus provides simultaneous removal and recovery and allows for continuous charge–discharge operation (Rommerskirchen et al. 2020; Shi et al. 2023; Xu et al. 2021, 2017). 

Several studies have explored various carbon materials and conductive additives, including activated carbon (AC), mesoporous carbon (Li et al. 2023), carbon nanotubes (CNTs) (Cho et al. 2019), carbon nanofibers (CNFs) (Mourshed et al. 2021), graphene (G) (Li et al. 2020), and graphene oxide (GO) (Li et al. 2020) to develop a high-performance flow electrode for capacitive deionization applications. CB has emerged as a promising material owing to its high electrical conductivity, large ion-accessible surface area and cost-effectiveness compared to other carbon-based conductive additives (Santos et al. 2019b). Additionally, the 2D graphite structure of CB facilitates the formation of percolation networks in flow electrode suspensions, enhancing charge transport efficiency (Hwang et al. 2021). When CB is charged, target ions penetrates its bent layers and adsorb onto the external surface, effectively shortening the ion diffusion path

<!-- page 3 -->
Page 3 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

(Yu et al. 2022). This mechanism reduces overall electrode resistance and increases the number of active particles in the percolation network, thereby improving ion removal efficiency (Ma et al. 2019). 

Successful application of FCDI is strongly dependent on the flow electrode material, which should acquire high electronic conductivity (Yu et al. 2022). To achieve that, different approaches have been employed including increasing the active material content, adding conductive additives, and utilizing high flow electrode concentration (Tang et al. 2020). The later, however, increases both the electrode channels clogging and the suspension viscosity, which leads to higher pumping energy (Shin et al. 2021). Accordingly, use of flow electrode material with good adsorption and electrical properties is recommended versus increasing its concentration. 

FCDI can generally operate in different modes depending on the feed and flow electrode flow arrangements. These include short-circuited closed cycle (SCC), isolated closed cycle (ICC), and single cycle (SC) modes. In the SCC mode, the charged electrode slurry flows into both the anode and cathode chambers separately, and the ions are adsorbed onto the charged electrode particles (Zhang et al. 2021). The positive and negative electrode slurries are then mixed downstream of the cell where the adsorbed ions are released into the electrolyte and the flow electrode is regenerated. In the ICC mode, the positively and negatively charged flow electrode are recirculated individually in their respective anode and cathode chambers, with no discharging process (Tauk et al. 2025). The SC operation mode involves a single flow loop for simultaneous adsorption and desorption at the charging state in feed stream (Doornbusch et al. 2016; Yang et al. 2017; Yu et al. 2022; Zhang et al. 2021). Several studies have demonstrated the effectiveness of FCDI for nutrient removal and recovery from wastewater. He et al. (2023) reported effective removal and recovery efficiency of 56.2–88.5% for  NH4+ using FCDI, with added advantage of producing a soil conditioner with a high N-fertilizer content suitable for soil improvements and agricultural applications (He et al. 2023). Also, Guo et al. (2024) achieved the removal and recovery efficiency of 56.88–74.26% for  NH4+ using innovative redox-active flow electrode (Guo et al. 2024). Additionally, He et al. (2022), developed a four-chamber flow capacitive deionization (FC-FCDI) for extraction of phosphorus from wastewater in the form of solid vivianite, achieving approximately 100% phosphorus recovery. Furthermore, Song et al. (2025), conducted a study on simultaneous removal and recovery of ammonium  (NH4+) and phosphate  (PO43−) ions from wastewater using FCDI, leading to formation of struvite nanowires on electrodes (Song et al. 2025). Their study achieved high removal efficiencies of 64.6% for ammonium and 87.3% of phosphorus, with additional benefit of lower energy consumption. Despite these advancements, challenges remain in optimizing charge efficiency and understanding ion transport mechanism in FCDI systems. To address these issues, different modeling approaches were proposed. Liu et al. (2022), developed a model to simulate dynamic ion transport and adsorption in porous electrodes, providing insights into the coupled processes governing FCDI performance (Liu et al. 2022). Similarly, Wang et al. (2025), introduced a two-phase flow model-driven optimization for charge percolation in FCDI, proposing two optimized flow channels designs to enhance effective collision between carbon particles and collector plates; a serpentine channel with a cylindrical obstacle (FCDI-O) and zig-zag shaped channel (FCDI-Z). Their study demonstrated a significant increase in flow electrode conductivity (80.4% for FCDI-O and 188.3% for FCDI-Z) and a reduction in desalination energy consumption (21.3% FCDI-O and 25.1% FCDI-Z) (Wang et al. 2025). 

Most studies utilizing these configurations have primarily focused on circulating flow electrodes in conjunction with single-pass feed flow, largely due to its practicality in

<!-- page 4 -->
F. N. Alphonce et al. 

**33** Page 4 of 25 

continuous operation. In this mode, salt removal efficiency is influenced by multiple factors, including the reactor’s hydraulic retention time, where higher removal rates necessitate lower feed flow velocities. However, reducing feed velocity can negatively impact mass transfer rates, limiting overall system performance. An alternative and potentially more efficient approach is the batch-recycle feed flow reactor configuration, which enables operation at higher feed flow velocities while achieving greater salt removal and recovery within a smaller process footprint. Given that this mode of operation is inherently unsteady-state, where ion removal and recovery vary with time, system modeling becomes essential for guiding reactor design and scale-up. While theoretical and simulation studies have been conducted for single-pass feed flow FCDI (Shi et al. 2023), there is a notable lack of research exploring its application in a batch-recycle feed flow mode, underscoring the need for further investigation into its potential advantages. 

The aim of this work is to address the above requirement through both theoretical and experimental investigation of the performance characteristics of an FCDI process operating in batch recycle feed for removal/recovery of phosphate from simulated wastewater. Initial comparison between AC and CB as flow electrode was conducted. The latter was tested before for desalination of NaCl solution and found more efficient than AC, but no reports are available on its use for phosphate recovery (Santos et al. 2019a). The study was conducted in an SCC mode, which has demonstrated high adsorption capacity and low energy consumption compared to other configurations (Yu et al. 2022). The research explores the influence of key parameters such as applied voltage, initial feed concentration, pH, flow rate and carbon content. The theoretical investigation involved development of a mathematical model to rationalize the change in phosphate concentration under different operating conditions and a comparison of the model prediction with the experimental data. It also involved applying statistical optimization approach to maximize phosphate removal using response surface methodology (RSM) with focus on optimizing operating conditions and developing a predictive mathematical model. By evaluating AC and CB flow electrodes, the study provides insights into material selection for enhanced phosphate removal efficiency. Additionally, it develops and validates a mathematical model to predict phosphate concentration dynamics under batch-recycle conditions, aiding in system optimization and scale-up. The research also explores the influence of key parameters such as applied voltage, initial feed concentration, pH, flow rate, and carbon content to improve charge utilization and energy efficiency. By integrating experimental findings with theoretical modeling, this study advances the understanding of ion transport mechanisms in FCDI, contributing to its potential as a sustainable wastewater treatment and nutrient recovery technology. To the best of our knowledge, both the process arrangement as well as the analytical treatment conducted in this investigation have not been reported before in the open literature for phosphate recovery from waste effluents. 

## **2  Materials and Methods** 

The materials used in this study, including sodium chloride (NaCl), sodium hydroxide (NaOH), hydrochloric acid (HCl), and potassium dihydrogen phosphate  (KH2PO4), were purchased from Alfa Aesar (Mississauga, Canada). AC was purchased from Fisher Scientific (UK), while CB was purchased from Thermo Scientific (USA). The ion exchange membranes (CEM-Ml 100 and AEM-Ml 200) were purchased from Snow Pure Water Technologies (USA). The characteristics of ion exchange membranes are presented in

<!-- page 5 -->
Page 5 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

Supplementary Material (SM) Table SM1. All the reagents were of analytical grade and were utilized without any modification. The present study was carried out in shortcircuited closed-cycle (SCC) mode (Fig. 1), which demonstrated high phosphate adsorption capacity and lower energy consumption compared to other FCDI configurations. Key operational parameters including applied voltage, initial phosphate concentration, pH, flow rate, and carbon content in the flow electrode were systematically investigated. A theoretical framework was developed involving a mathematical model to describe changes in phosphate concentration under varying operating conditions, and the model’s predictions were validated against experimental results. Furthermore, statistical optimization was performed using response surface methodology (RSM) to maximize phosphate removal by identifying optimal operating conditions. Overall, the study contributes a validated predictive model for phosphate removal in FCDI systems operated under batch-recycle conditions, supporting future system optimization and scale-up efforts. 

### **2.1  Experimental Setup** 

The FCDI reactor used in this process (Fig. 2a) was made of 160 × 150 × 190 mm unit based on ED- 64004-PCCell design (GMBH, Heusweiler, Germany). The unit consisted of Pt/Ir coating current collectors housed in a rectangular channel separated by a membrane stack. The latter included silicone gaskets, cation and anion IEMs (CEM and AEM, respectively, with active area of 64  cm<sup>2</sup> ), and polypropylene netting spacers for mass transfer enhancement. The reactor internal design provided crossflow pattern between adjacent membrane channels, as shown in Fig. 2b _._ 

All experiments were conducted in SCC batch recycle mode at constant voltage ~ 1.2 V (BK PRECISION, VPS 6020) to avoid Faradaic reactions (Liu et al. 2020). The flow electrode suspensions were prepared by mixing 0.5–2.5 wt% of AC or CB in 500 mL of 1 g/L NaCl and stirring overnight. Varied concentrations of  KH2PO4 in DI water (4–500 mg/L) were used as feed solutions to simulate wide range phosphate strength wastewater. The quality of simulated wastewater is presented in Table SM2. The conductivity and pH of the feed and effluent solutions were measured every 



<!-- Start of picture text -->
© Anion @ Cation<br>i oei ena<br>roa‘econ (-) ee? : on<br>PE ° )<br>H Flow = 0 e one<br>“Electrode.eeeeneaeee ere a .™ = eo .<br>oe © eu eo OM eo H<br>: ee © eo oe i<br>ee 2 e¢ 0%<br><!-- End of picture text -->

**Fig. 1** SSC mode of operation for FCDI

<!-- page 6 -->
F. N. Alphonce et al. 

**33** Page 6 of 25 



<!-- Start of picture text -->
@ Cc)<br>Outlet Inlet<br>streams streams<br>Inet<br>(stream1)<br>|<br>a!<br>55 8 8<br>o0— 0.0a;<br>{<br>ra, (steam)outiet<br>,<br>Membranes<br>and spacers<br><!-- End of picture text -->

**Fig. 2** ( **a** ) Schematic of the FCDI cell; ( **b** ) Flow configuration inside the cell 

10 min using an Accumet AB330, Fisherbrand conductivity meter, and an ORION STAR A111, Thermo Scientific pH meter. After each experiment, the FCDI cell was rinsed with deionized water and the flow electrode suspension was filtered using a 0.45 µm filter paper for phosphate ion analysis in the aqueous phase using HACH standard tests (TNT 844) with a spectrophotometer (HACH, Loveland, Co. DR6000). The surface morphology of AC and CB was characterized by a scanning electron microscope coupled with Energy Dispersive X-ray (SEM–EDX, JEOL-JSM07600 F, Japan). The specific surface area of AC and CB was determined using the Brunner-EmmettTeller (BET, Macrometrics Instrument Corporation Tristar II 3020, State of Georgia, US) method, and the pore size distribution was obtained by the Barrett-Joyner-Halenda (BJH) method. The crystal structure of AC and CB was determined by using X-Ray Diffraction (XRD, RIGAKU miniFlex600, Japan), and the chemical composition of AC and CB surfaces was analyzed by X-ray photoelectron spectroscopy (XPS, ESCALAB250Xi, Thermo Fisher Scientific, UK). 

The FCDI performance was determined by phosphate removal efficiency ( _RE_ , %), removal rate ( _RR_ , mg/min), removal capacity ( _RC_ , mg/g), and charge efficiency ( _CE_ , %) according to the following equations:

<!-- page 7 -->
Page 7 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 





The relationship between _RE_ and removal rate ( _RR_ , mg/min) is given as: 



where _C_ 0 and _Cf_ are the feed solution initial and final phosphate concentrations in mg/L (g.m<sup>−3</sup> _)_ , respectively; _F_ is the Faraday constant _(96,485 C.mol_<sup>_−1_</sup> _)_ ; _V_ is the volume of the feed solution (L); _I_ is the current _(A)_ ; _M_ is the P molar mass _(30.9 g.mol_<sup>_−1_</sup> _)_ ; _wt_ % is the carbon content in the flow electrode _(%)_ ; _Mc_ the flow electrode mass _(g)_ ; and _t_ the experiment time (min), while 10<sup>−3</sup> and 60 are conversion factors. 

## **3  Results and Discussion** 

### **3.1  Process Model** 

This section presents an approximate ionic transport model for the batch circulation process used in this investigation. The analysis considers potassium dihydrogen phosphate  (KH2PO4) in the feed channel and a suspension of carbon black (CB) in water in the flow electrode channel. The two channels are separated by ion exchange membranes (IEM) which are assumed to be ideally selective for anions and cations in the anode and in the cathode sides, respectively. 

In this treatment, only half the cell involving the transport of the dihydrogen phosphate ions  (H2PO4−) is considered, as shown in Fig. 3. In developing the ionic transport model for phosphate removal in the FCDI system, dihydrogen phosphate  (H2PO4−) was considered the predominant ionic species due to its dominance at the operating pH range of 5.5–7.0. This assumption aligns with the natural speciation behavior of phosphoric acid, where  H2PO4− remains the most stable form below its second dissociation constant  (pKa2 = 7.2) (Bian et al. 2020). Additionally,  H2PO4− possesses a higher diffusion coefficient and greater ion mobility 



<!-- Start of picture text -->
se sese pe edi ete tere re reste tere re reed ieee eee<br>tL Feed (KH,PO,) _l<br>=<br>= FlowElectrode(CB) ©<br>i + H<br><!-- End of picture text -->

**Fig. 3** Schematics for process modeling

<!-- page 8 -->
F. N. Alphonce et al. 

**33** Page 8 of 25 

compared to its divalent and trivalent counterparts, facilitating more efficient transport under an applied electric field. This simplification not only reflects realistic experimental conditions but also enhances the model accuracy by focusing on the primary species responsible for phosphate removal. Both the feed and flow electrode channels are assumed to be perfectly mixed. The ionic transport is assumed to be mainly contributed by migrative, and diffusive transport mechanisms caused by the applied electric potential and the concentration gradients across the membrane and the boundary layers at the feed and flow electrode sides. Taking the dihydrogen phosphate ion concentrations in the feed and flow electrode channels as _c_ and _ce (g.m_<sup>_−3_</sup> _)_ respectively, a mass balance gives: 



in which _V1_ is the total volume _(m_<sup>_3_</sup> _)_ of the feed flow; _V2_ is the volume _(m_<sup>_3_</sup> _)_ of the flow electrode; _t_ is the time _(sec)_ , and _K1_ and _K2_ are transport coefficients _(m_<sup>_3_</sup> _.sec_<sup>_−1_</sup> _)_ for the diffusive and migrative transport mechanism, respectively. Equations (6) and (7) can be integrated as: 



### **3.1.1  Transport Coefficients** 

_The diffusive transport coefficient K1_ is assumed to account for the mass transfer at the feed side ( _kf_ ), the flow electrode side ( _ke_ ), as well as the membrane ( _km_ ) _(m.sec_<sup>_−1_</sup> _)_ . Assuming _A_ to be the effective membrane transfer area ( _m_<sup>_2_</sup> ) and using a resistance in series approach, _K1_ may be expressed as: 



Both _kf_ and _ke (m.sec_<sup>_−1_</sup> _)_ can be determined using the Sherwood correlation for laminar flow in parallel electrochemical cells given as (Ma et al. 2019): 



In Eq. (10), _de_ and _l_ are the channel hydraulic diameter and length _(m)_ , respectively, and _Re and Sc_ are the dimensionless _Reynolds_ and _Schmidt_ numbers respectively. The membrane transfer coefficient _km_ , which accounts for the membrane diffusional permeability, is determined using an effective diffusion coefficient _De (m_<sup>_2_</sup> _.sec_<sup>_−1_</sup> _)_ based on the membrane properties and the bulk solute diffusion coefficient _D (m_<sup>_2_</sup> _.sec_<sup>_−1_</sup> _)_ as (Rommerskirchen et al. 2018):

<!-- page 9 -->
Page 9 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 



in which, _tm_ is the membrane thickness _(m)_ and _λ_ is a dimensionless diffusion hindering factor that depends on the membrane porosity _ε_ and tortuosity (dimensionless) _휏_ = (2 − _휀_ )<sup>2</sup> ∕ _휀_ . 

_The migration transport coefficient K2_ is assumed to depend mainly on the applied electrical potential, the ionic mobility, which is the product of the ion valence _zi_ and the diffusion coefficient, and an effective transport thickness that accounts for the membrane and the boundary layers thicknesses at the feed and flow electrode sides. An expression for _K2_ may then be written as (Moschona et al. 2022): 



In Eq. (12), Δ _φ_ represents half the applied cell voltage _Vc_ made dimensionless by dividing by the thermal voltage _VT (J.C_<sup>_−1_</sup> _or V)_ ; _zi_ , the ion valance, _Σδ_ , the total transport resistance _(s.m_<sup>_−1_</sup> _)_ ; _T_ the temperature _(K)_ ; _kB_ the Boltzmann constant _(1.3806_ × _10_<sup>_–23_</sup> _JK_<sup>_−1_</sup> _)_ ; _e_ the electron charge _(C)_ ; _R_ the gas constant _(8.314 Jmol_<sup>_−1_</sup> _.K)_ ; and _F_ the Faraday’s constant _(96,485 C.mol_<sup>_−1_</sup> _)_ . The term _η_ is a dimensionless empirically determined factor to account for potential losses as well as CB ionic adsorption and desorption efficiencies. 

### **3.2  Experimental Results** 

### **3.2.1  Characterization of Activated Carbon and Carbon Black** 

The SEM/EDX micrographs for AC and CB are presented in Fig. 4. The BET surface area of the pristine AC and CB were 1300 and 75  m<sup>2</sup> /g, respectively, with pore volumes of 0.87 and 0.18  cm<sup>3</sup> /g (Table 1). The pore diameter varied from 0.58 to 4.82 nm for both AC and CB. The results demonstrate that AC is composed mostly of ~ 3 nm micropores while CB 



**Fig. 4** SEM/EDX images of: ( **a** ) AC; and ( **b** ) CB

<!-- page 10 -->
F. N. Alphonce et al. 

**33** Page 10 of 25 

**Table 1** AC and CB surface area and pore size 

|Sample ID|BETsurface area<br>(m<sup>2</sup>/g)|Pore volume<br>(cm<sup>3</sup>/g)|Pore diameter<br>(nm)|Internal surface<br>area  (m<sup>2</sup>/g)|External<br>surface area<br>(m<sup>2</sup>/g)|
|---|---|---|---|---|---|
|AC|1300|0.87|0.58|837.89|332.42|
|CB|75|0.18|4.82|0|75|



has mostly ~ 4.62 nm mesopores. It can also be seen that AC has a much higher specific surface area than CB and that all the specific surface area of CB is derived from the external surface, while the specific surface area of AC is mostly due to micropores. Additional details regarding the characterization of AC and CB electrode materials are available in the Supplementary Material, Section SM1. 

### **3.2.2  Phosphate Removal** 

Initially, the FCDI system was operated at different time intervals between 1 and 10 h at a flow rate of 420 mL/min at zero voltage to quantify the possible phosphate removal by adsorption alone. The conductivity of the feed solution was measured before and after each experiment. A 500 mg/L phosphate in feed solution was used throughout most of the experiments to account for worst-case scenario of high phosphate loading wastewater as well as to achieve better accuracy of phosphate analysis. At pH ~ 5.0 (natural pH of 500 mg/L  KH2PO4), physical adsorption of phosphate was slightly higher on AC than on CB due to the higher surface area of AC, and the adsorption equilibrium was reached after 6 h as shown in Fig. 5. 

The equilibrium phosphate removal by adsorption alone was only 18.94 ± 0.59% and 17.43 ± 0.61% for AC and CB flow electrodes, respectively. Although AC has a much higher surface area than CB, the physical adsorption of phosphate ions on AC is not significantly higher. It is possible that  H2PO4− (dominant phosphate species at the operating pH of around 5–6) may not be able to diffuse through the micropores of AC due to steric hindrance of relatively large and asymmetric shape (tetrahedral with one lone pair of electrons) of  HPO42− ions. In the presence of an applied voltage of 1.2 V, a much higher removal of phosphate was observed using CB compared to AC as shown in Fig. 5 (data presented in Table SM3). 

These results confirm that the electromotive force is the dominant driving force for phosphate removal. The higher removal efficiency of CB compared to AC can be attributed to the better conductivity of CB owing to higher crystallinity and the presence of more mesopores (data presented in Text SM1). It was reported previously that the presence of mesopores leads to a highly active surface area for the adsorption of ions (Ighalo et al. 2021). Pore structure and size are significant factors in electrosorption because they affect ion transport and the formation of an electrical double layer (EDL). On one hand, smaller pores produce a greater surface area-to-volume ratio. On the other hand, when the pore size begins to approach the size of ions in the solution, there is a possibility for the electric double layer (EDL) to overlap and reduce the electrosorption efficiency (Shocron et al. 2022). Furthermore, CB has been known for its superior electric conductivity compared to AC (Arbuzov et al. 2024). Electrodes with higher conductivity can establish stronger electric fields under applied voltage, thereby enhancing the acceleration of ion migration. Additionally, the larger number of surface functional groups on AC may have negatively

<!-- page 11 -->
Page 11 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 



<!-- Start of picture text -->
100<br>= iz a -{- 4- 4 cB.12V<br>835 .° X 7 4 4 Pid jet<br>© 60 yk<br>= ¥ 3<br>$ A<br>£ 7<br>E aot #<br>a<br>2A<br>i: * jaredy ACOV<br>| eecpessony TT »~ CBLOV<br>0<br>0 1 2 3 4 5 6 7 8 9 40<br>Time (h)<br><!-- End of picture text -->

**Fig. 5** Phosphate removal by physical adsorption at 0 V and 1.2 V for both AC and CB 

influenced the adsorption affinity for phosphate ions due to either competitive adsorption or repulsion effects, potentially reducing phosphate intake (Yang et al. 2019). 

A maximum of 91.48 ± 0.99% and 79.24 ± 0.61% phosphate removal was obtained for CB and AC, respectively as shown in Fig. 5. Electrosorption was faster in the initial 3–4 h while percent removal reached a plateau after 6 h indicating saturation of electrosorption sites along with reduced concentration in the feed. Figure 6 further shows the enhancement effect of applied voltage on the removal rate and charge efficiencies. Based on the above results, it was concluded that CB is more efficient for phosphate removal than AC which is consistent with previous studies for desalination of NaCl solution (Ma et al. 2020). Accordingly, the rest of the investigations were conducted using CB as flow electrode. 

### **3.2.3  Effect of Feed Flowrate** 

The flow rate and flow direction of the feed solution can significantly influence the transport of phosphate species from the feed chamber to the flow electrode chamber. As shown in Fig. 7, increasing the feed flow rate from 140 to 840 mL/min led to an increase in both phosphate removal rate from 0.69 ± 0.03 to 0.92 ± 0.03 mg/min. Additionally, the removal capacity and charge efficiency of the CB flow electrode improved from 33.10 ± 0.33 mg/g, and 71.50 ± 0.35% to 44.03 ± 0.29 mg/g, and 95.10 ± 0.34%, respectively. This enhancement is attributed to the reduction of the diffusion boundary layer and improved mass transfer at higher fluid velocities (Xu and Pan 2023). Despite the longer residence time

<!-- page 12 -->
F. N. Alphonce et al. 

**33** Page 12 of 25 



<!-- Start of picture text -->
(a) (b)<br>: 12 Thana oan Pe) 12<br>A carom lak (C8) 100 | ccarbonsickTondoe8 Sh<br>i A 20 fb/<br>; :<br>oO 0 oa os 12 0 002s aaa a2<br>‘Applied Voltage (V) ‘Applied Voltage (V)<br><!-- End of picture text -->

**Fig. 6** ( **a** ) Phosphate removal rate; and ( **b** ) charge efficiency under different applied voltages 

at lower flow rates, mass transfer limitations become predominant due to concentration polarization near the electrode surface. However, the observed trend is nonlinear, with only marginal improvements in performance beyond a certain flow rate. At higher flow rates, the reduced residence time limits the duration available for effective ion adsorption, leading the system to reach a saturation point where further increases in flow rate no longer result in significant enhancements in removal efficiency. 

capacity and charge efficiency of CB. 

### **3.2.4  Effect of Initial Phosphate Concentration** 

To investigate the effect of initial phosphate feed concentration on FCDI performance, experiments were conducted using feed concentrations ranging from 100–600 mg/L. Figure 8 shows that the phosphate removal capacity and rate increase with increasing initial feed concentrations. The highest removal capacity of 6.5 mg/g and rate of 2 mg/min, respectively, was observed at the highest phosphate feed concentration of 600 mg/L. This may be attributed to the increase in mass transfer driving force; in addition, the increase in ion concentration in the feed solution reduces the ohmic resistance, which is in favor of phosphate enrichments and makes more contact between ions and flow electrode during 



<!-- Start of picture text -->
(@) ()<br>: to ‘m<br>i~~= rd- oo od Bol -”At ----4----4----4 wt<br>or ¥ a<br>os o 200 ~~ 400 ~~ «a0 ~~ e00 1000 oo 0 a0 we wo eee°<br>Flowrate (mL/min) Flowrate (mLimin)<br><!-- End of picture text -->

**Fig. 7** Effect of feed flowrate on ( **a** ) removal rate; and ( **b** ) removal

<!-- page 13 -->
Page 13 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 



<!-- Start of picture text -->
8.0 40<br>@ Removal Capacity (mg/g)<br>4 Removal Rate (mg/min)<br>BS 60 $ 30 =<br>; yA :<br>5 40 Pal 2.0 i<br>:a<br>&<br>20 eg 1 aye 10 €<br>0.0 BS 0.0<br>0 200 400 600 800<br>Initial (P) Concentration (mg/L)<br><!-- End of picture text -->

**Fig. 8** Effect of initial concentration on phosphate removal capacity and rate 

the FCDI process (Tran et al. 2022). The concentration of 600 mg/L was employed in this study to determine the worse-case scenario of high phosphate loading in wastewater effluents. 

### **3.2.5  Effect of Initial pH of Feed Solution** 

The effect of the initial feed solution pH was studied in the range between 2.0 to 12.0. The pH was adjusted using 0.5 M NaOH and 0.5 M HCl. The natural pH value of 500 mg/L  KH2PO4 was 5.02. As the pH increases from 2, the removal capacity and efficiency gradually increase till a pH 7 is reached, and then, decreases with increasing pH. The dominant phosphate species exist in different forms as the pH of the feed solution changes (Usman et al. 2022). In acidic environment (pH 2.0–7.0), monovalent dihydrogen phosphate  (H2PO4−) dominates (Wang et al. 2022), and in an alkaline environment (pH 7.2–12.0) (Ren et al. 2022), divalent monohydrogen phosphate  (HPO42−) dominates (Wang et al. 2022), according to the dissociation reactions: 



Since the diffusion coefficient of  H2PO4−  (Dc = 8.79 ×  10–10  m2s−1) is greater than that of  HPO42−  (Dc = 4.39 ×  10–10  m2s−1), and the hydrated radius of  H2PO4−  (Hr = 0.302 nm) is smaller than that of  HPO42−  (Hr = 0.327 nm) (Bian et al. 2020),  H2PO4− would preferably transfer from the feed solution to the flow electrode compared to  HPO42−.

<!-- page 14 -->
F. N. Alphonce et al. 

**33** Page 14 of 25 



<!-- Start of picture text -->
= Removal Capacity (mg/g)<br>- Removal Efficiency (%)<br>8.0 80<br>? 6.0 6 =<br>i 4.0 40 j<br>g3<br>i20 20 j<br>0.0 C)<br>2 4 6 7 8 1012<br>pH<br><!-- End of picture text -->

**Fig. 9** Effect of initial pH on phosphate removal capacity and efficiency 

This explains the higher removal at neutral and acidic pH. Also, it was reported that the adsorption free-energy of  H2PO4− is lower than that of  HPO42−, making  H2PO4− more easily adsorbed on the surface of the adsorbent than  HPO42− species (Yang et al. 2024). The observed plateau (Fig. 9) in removal efficiency at pH 2–4, and the increase to maximum at pH 7 can be attributed to combination of different factors including electrosorption competition, ion mobility, and electrode surface interactions. At low pH (2–4), the presence of excess  H3PO4 (neutral phosphoric acid) reduces electrostatic attraction, limiting phosphate adsorption despite the high concentration of  H2PO4− (Ma et al. 2024). As the pH increases,  H2PO4− becomes the dominant species, reaching maximum concentration at pH of ~ 4.67. However, the highest removal efficiency is observed at pH of ~ 7, which can be ascribed by higher charge density and smaller hydrated radius of H2PO4− (Bian et al. 2020), facilitating its transport and electrosorption compared to the divalent  H2PO42− species that becomes more prominent at higher pH. Additionally, electrode surface interactions play crucial role, as pH-dependent changes in surface charge influence phosphate adsorption kinetics and overall removal performance (Deng et al. 2021). 

### **3.2.6  Effect of Flow Electrode Carbon Dosage** 

Increasing carbon dosage increased the phosphate removal rate, the charge efficiency and removal capacity (Fig. 10). This improvement can be attributed to the increase in active sites and surface area, resulting in higher removal rates (Zhang et al. 2024). Additionally, higher carbon loading enhances charge transport within the flow electrode, allowing greater electronic charge percolation and reducing system electrical resistance

<!-- page 15 -->
Page 15 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 



<!-- Start of picture text -->
(a) ' (b) t28 =<br>bs oe Boo fect wf<br>Fol ¥ Tas af<br>i : i | é<br>os<br>“ °° :<br>o osactrode1 C8 Concentration15 2 25 3 os Keds1 68 Concentration1S 2 (at) 25<br><!-- End of picture text -->

**Fig. 10** Effect of % carbon on: ( **a** ) removal rate; and ( **b** ) removal 

(Zhang et al. 2020). The increased carbon content also enhances the electric double layer (EDL) capacity, promoting more effective phosphate ion removal (Siciliano et al. 2020). However, higher loadings also lead to increased pumping energy consumption and raise the risk of clogging within the electrode chamber. The flow electrode loading used in this study (0.5–2.5 wt%) is considered dilute compared to the typical range of 5–20 wt% reported in the literature (Yang et al. 2021; Zhang et al. 2021). Such low loadings can reduce electrical conductivity and the number of available adsorption sites, potentially increasing the contribution of the electrodialytic mechanism by enhancing ion migration through the ion-exchange membranes under the applied electric field. While the individual contributions of capacitive and electrodialytic mechanisms were not explicitly quantified in this work, future studies could focus on isolating these mechanisms to provide a clearer understanding of their respective roles in phosphate removal efficiency, especially under varying carbon loadings. capacity and charge efficiency. 

### **3.2.7  Phosphate Recovery** 

Phosphate was recovered as a concentrate by filtering the flow electrode suspensions using 0.45 µm filter papers, and the concentration of phosphate in the filtrate was analyzed using HACH standard tests method (TNT 844) with a spectrophotometer (HACH, DR6000). The percentage of phosphate recovered at various voltages is shown in Fig. 11a _._ Similar to the trends of phosphate removal, recovery appears to linearly increase with voltage. Figure 11b shows that the conductivity of the feed solution decreased throughout the process, while the conductivity of the flow electrode solution increased accordingly. This indicates that phosphate ions are transferred from the feed solution and adsorbed by the flow electrode resulting in a rising conductivity. The observed discrepancy between the increase in conductivity of the flow electrode and the corresponding decrease in the feed solution’s conductivity is likely attributed to the adsorption of phosphate ions onto the surfaces of CB flow electrodes, as well as potential adsorption on the internal surfaces of the tubing and electrode chambers. This adsorption reduces the number of free ions in the flow electrode suspension, thereby limiting the proportionally equal rise in conductivity. Although not explored in the present study, the recovered phosphate can be further concentrated from flow electrode solution after filtration through several strategies (Yu et al. 2022). Chemical precipitation using reagents

<!-- page 16 -->
F. N. Alphonce et al. 

**33** Page 16 of 25 



<!-- Start of picture text -->
(@) ©)<br>* anor (tf oa fone "e<br>2” ee © ere co emanee z<br>esst i He , pag OF 10 i<br>Je wota 3 400 + eect+ |<br>wf } 0 ; cae 10 5<br>| oe z cand AOA,<br>Ew .<br>ad ao 3 aw : 3<br>Hy<br>o oz os 08ST bad o .o 2 «4 6 8 © 1500<br>Voltage (V) Nasal<br><!-- End of picture text -->

**Fig. 11** ( **a** ) Phosphate recovery with voltage; and ( **b** ) change in 

such as calcium or magnesium salts facilitates the formation of insoluble compounds like calcium phosphate or struvite, which can then be separated from the solution (Ye et al. 2017). Similarly, electrochemical precipitation using sacrificial electrodes offers another pathway for recovery as useful phosphate containing compounds (Ren et al. 2022). Additionally, pH modification and electrode material modification are found to be efficient pathways for enhancing phosphate desorption and selective recovery in FCDI systems (Bian et al. 2020; Zhang et al. 2021). 

conductivity of the feed and flow electrode on with time. 

### **3.3  Comparison of Model Prediction with Experimental Data** 

Based on the experimental data, the following expression for _η_ (Eq. 13) was developed, and was found to depend on the ratio of CB in the flow electrode to that of initial feed phosphate concentrations ( _CCB/CO_ ), as, 



In Fig. 12a, change in phosphate concentration with time is plotted for initial concentrations of 60 mg/L and 30 mg/L with experimental conditions: pH 5.04, 1.2 V, 2% carbon content in the flow electrode and 420 mL/min flow rate. In Fig. 12b, the change in the dimensionless concentration _(c/co)_ is plotted against the reduced time _(t/tmax)_ to allow for the difference in time span required to reach a quasi-steady state for the high and low initial concentrations presented. 

The model satisfactorily predicts the change in P concentration both at higher and lower concentrations with  R<sup>2</sup> value of 0.986. The model agreement with wide range of experimental feed concentrations including high values, also reflects its applicability for extended operation time typically required for high strength feed. It must be considered, however, that synthetic wastewater was used in this development, which may be different from real wastewater where interference with other components may occur.

<!-- page 17 -->
Page 17 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 



<!-- Start of picture text -->
(a) (b)<br>750 12<br>? na () Concentration¢ 60 mg/t = Int) Concentration= 500 mg/L.<br>soo } 30mg. gfos #60 molt<br>oo oa os 12 oo on os 42<br>Time (h) ReducedTime, ou ()<br>()<br>1 —<br>os Rea 0906 om:éFail<br>= ua<br>“4 ta<br>a4<br>oz} a<br>oo: 04 08 o@ +<br>ExperimentalC/C, (-)<br><!-- End of picture text -->

**Fig. 12** Comparison of model and experimental data for: ( **a** ) change in concentration with time; ( **b** ) reduced concentration versus reduced time; and ( **c** ) calculated versus experimental values 

### **3.4  . Experimental Design of Response Surface Methodology** 

The Box-Behnken design (BBD) was applied for RSM optimization of experimental parameters of FCDI phosphate removal using CB flow electrode. Based on the preliminary single-factor experiments, the four primary chosen variables included initial phosphate concentration ( _A_ ), pH of the feed solution ( _B_ ), carbon content of the flow electrode ( _C_ ), and flow rate of the feed solution ( _D_ ). A three-level experimental plan of 29 runs in randomized mode (five central points) was implemented and the response was registered as removal efficiency ( _Y_ ). The variables and levels of BBD experimental design are given in Table 2. Since the applied voltage (0.2–1.2 V) was found to have a direct linear relationship with the removal rate (Fig. 6), for simplification, neither voltage nor current density was taken as a variable for the present analysis. The voltage value of 1.2 V, which gave the maximum removal rate while avoiding water electrolysis, was selected as the operating voltage. The response surface design configuration and actual experimental design grid are shown in Table SM4. The Design-Expert software version 13.05.0 (StatEase, Inc.) was employed to evaluate the experimental results using determination coefficient  (R<sup>2</sup> ).

<!-- page 18 -->
F. N. Alphonce et al. 

**33** Page 18 of 25 

**Table 2** Factors, levels, and codes for the Box-Behnken design 

|Variables, unit|Code|Level values|||
|---|---|---|---|---|
|||Low (− 1)|Middle (0)|High (+ 1)|
|Initial concentration (mg/L)|_A_|100|350|600|
|Initial pH|_B_|2|6|10|
|Carbon content (wt.%)|_C_|0.5|2.75|5|
|Flow rate (mL/min)|_D_|5|15|25|



### **3.4.1  Building and Fitting of the Quadratic Polynomial Model** 

The interaction of different experimental parameters was evaluated on phosphate removal efficiency to find the optimum conditions. Linear, two-factor interaction (2 FI), quadratic and cubic models were used to fit the experimental data to obtain the regression equations. Three different tests, including sequential model sum of squares, lack of fit tests, and model summary statistics, were performed to determine the accordance and applicability of various models, and the results are summarized in Table SM5. Based on the results, the quadratic model was found to be appropriate for further studies. Additionally, the difference between the Adjusted  R<sup>2</sup> and Predicted  R<sup>2</sup> was less than 0.2 indicating that the model fits the data reasonably well. 

A quadratic equation relating the tested parameters and phosphate removal efficiency was obtained. Only significant terms (p-value < 0.05) affecting the response are shown in Eq. (14): 



where _Y_ is the response for phosphate removal efficiency. The coded values _A, B, C_ and _D_ are the corresponding values of the main impact parameters, initial concentration of phosphate (mg/L), initial pH, carbon content (wt%), and flow rate (mL/min), respectively. 

### **3.4.2  ANOVA of the Quadratic Model** 

The analysis of variance (ANOVA) results in Table SM6 show that the equation is sufficient to reveal the existence of actual relatedness between the response and effective variables. The significance of each coefficient was determined by F- and p-values, where the higher F-values and the lower p-values represent a greater significance (Chelladurai et al. 2021). It can be observed from Table SM6 that the interaction of variables is highly conspicuous. The F-value of _Y_ (199.35) with low probability values (p < 0.0001) provided high significance for the regression model. The table SM6 shows only those parameters which are significant (p < 0.05) to the model, and hence, all other terms are eliminated. Although the p-value for B (initial pH) was > 0.05, it was included in the model since it had very high interaction with other parameters and was one of the main factors identified from experiments to have a significant effect on the phosphate removal. The “Lack of Fit” p-value of 0.7316 for _Y_ implies that the lack of fit was not significant and that the models fits well. Furthermore, the quality of model fitting is also assessed using the determination coefficient  R<sup>2</sup> (Jamali Keikha et al. 2024). The normal probability plot of studentized

<!-- page 19 -->
Page 19 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

residuals was used to diagnose the actual responses and predicted responses of the models (Li et al. 2024). It can be seen from Fig. SM4a and SM4b that the data points closely followed a straight line in the normal probability plot, indicating that the development of the model was reasonable, and ANOVA results were suitable. 

### **3.4.3  Interaction Effects of Parameters on Response Values** 

As shown in Table SM4, with the combination of any two of the four parameters obtained by RSM, initial phosphate concentration, pH, carbon content, and flow rate were seemingly the significant factors of the model as they have a low p-value (< 0.0001). The 3D response surface plot generated by the software was used to understand the interaction between independent variables and dependent factors. Figure 13a shows the interaction of initial phosphate concentration in the feed solution and carbon content of the flow electrode on phosphate removal. The highest phosphate removal efficiency was observed when the feed solution had a low phosphate concentration and flow electrode had a high carbon content. An increase in carbon loading increases the active surface area for electrosorption. These results agree with earlier ones obtained by varying single parameters. At higher phosphate concentration, a greater number of phosphate ions compete for the available adsorption sites on the flow electrode, leading to site saturation and reduced removal efficiency (Zhang et al. 2021). Additionally, higher ionic strength in solution 



<!-- Start of picture text -->
@ etttI Cy ”(b) EEECO aa<br>=< ~ Seen Cede TT<br>i (eS Nee A<br>> aa eee a<br>@ ou<br>(oe eee<br>i DB ge— —~,<br>Nace’<br>| A<br>€ Carbon content (wt) - “ ‘ . ialpot<br><!-- End of picture text -->

**Fig. 13** 3D response surface interaction on removal efficiency: ( **a** ) initial concentration with carbon content; ( **b** ) initial concentration with feed flow rate; and ( **c** ) carbon content with pH

<!-- page 20 -->
F. N. Alphonce et al. 

**33** Page 20 of 25 

**Table 3** Optimized solutions based on Design-Expert software 

|_A_: Initial|_B_: Initial|_C_: Carbon content|_D_: Flow rate|_Y:_Removal<br>fi|Desirability|Remark|
|---|---|---|---|---|---|---|
|concentration<br>(mg/L)|pH|(wt.%)|(mL/min)|efficiency (%)|||
|300|7.5|0.5|286|79|0.75|Selected|



results in electrostatic shielding, which weakens the effective electric field driving the ion transport and reduces the electrosorption efficiency (Tang et al. 2020). Furthermore, the capacitive charge storage capacity of the FCDI system is finite, meaning that beyond a certain threshold, the electrodes can no longer efficiently store and remove additional ions, causing a decline in removal efficiency despite the feed concentration (Tauk et al. 2025). Figure 13b shows the interaction of initial feed concentration and flow rate on phosphate removal efficiency. As the flow rate increased the removal efficiency also increased. However, around 400–500 mL/min, the efficiency plateaus and then slightly decreases when the flow rates are increased further. The initial rise in efficiency with flow rate can be attributed to an increase in mixing, and hence, ion transfer. However, very high flow rates inside the cell prevent some of the ions from crossing the membranes and reaching the respective chambers before they exit the feed channel. Phosphate removal efficiency was observed to be higher at intermediate pH and has peaks between pH of 6 and 8 (Fig. 13c) as also seen earlier in Fig. 7. 

### **3.4.4  Optimization of Operational Parameters** 

Numerical optimization was done using Design-Expert software (version 13.05.0) to maximize phosphate removal efficiency while minimizing carbon content and flow rate for initial feed concentration 100–300 mg/L and the initial pH 5–8. The carbon content and flow rate were minimized to reduce pumping energy. The phosphate concentration of typical high-strength wastewaters like animal and poultry wastewaters is between 50 and 300 mg/L while wastewaters with pH close to neutral ensure that operational challenges are kept limited (Velusamy et al. 2021). Eighteen different solutions were found with different levels of independent variables. The solution with maximum desirability value was selected as presented in Table 3. 

### **3.4.5  Validation of Optimal Solutions under RSM** 

During the validation tests, the FCDI system was operated for 1 h under optimized parameters by RSM, including initial P concentration (300 mg/L), initial pH (7.5), carbon content (0.5 wt.%), and flow rate (286 mL/min). To prevent the impact of unintentional errors, three repeated validation tests were carried out at the level of chosen optimal conditions, and the average value on phosphate removal was 82.1 ± 2.3%, which was within the 95% confidence intervals of the predicted data. The results demonstrated that BBD under RSM was an effective and consistent method for optimizing experimental conditions of the FCDI system for better performance on phosphate removal and subsequent recovery.

<!-- page 21 -->
Page 21 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

### **3.4.6  Limitations of the Study** 

This study evaluates the potential application of flow-electrode capacitive deionization (FCDI) for phosphate removal and recovery. Several limitations should be acknowledged. The study was conducted using synthetic wastewater, which does not fully replicate the complexity of real wastewater, where competing ions and organic matter may influence phosphate removal (Song et al. 2025). Additionally, consideration of energy consumption and cost, optimum electrode materials, system design, and operating conditions are necessary to enhance energy efficiency and economic feasibility for large-scale applications. Moreover, scaling and industrial feasibility remains untested, and factors such as process integration with existing wastewater treatment systems must be explored to facilitate largescale deployment. Addressing these limitations through further experimental studies and system optimizations will be essential for advancing FCDI as a viable sustainable technology for nutrient recovery in wastewater treatment. 

## **4  Conclusions** 

The performance of the flow deionization (FCDI) process operating in Short-Circuited Closed Cycle (SCC) mode was investigated for phosphate removal and recovery from synthetic wastewater using carbon black (CB) and activated carbon (AC) as the flow electrode. Among the variables studied, the applied voltage and initial feed pH had the most significant influence on phosphate removal. While the applied voltage serves as the primary driving force for ion separation, the initial feed pH affects both the speciation of phosphate ions and the concentration of competing hydroxide ions (OH ⁻ ), which can interfere with the electrosorption process. 

The results indicate that electrosorption is the dominant mechanism for phosphate removal, with CB exhibiting superior performance compared to AC. This enhanced performance is attributed to the higher electrical conductivity of CB, resulting from its elevated carbon-to-oxygen (C/O) ratio and greater degree of graphitization. An approximate analytical model was developed to describe the unsteady-state behavior of feed concentration under various operating conditions, which showed strong agreement with the experimental data. Furthermore, the effects and interactions of initial phosphate concentration, pH, flow rate, and flow electrode carbon content on phosphate removal efficiency were examined using Response Surface Methodology (RSM). A maximum phosphate removal efficiency of approximately 92% was achieved using CB as the flow electrode, compared to 80% for AC under identical operating conditions. These results highlight the potential of FCDI with CB electrodes for the efficient treatment and recovery of both clean water and nutrients from wastewater effluents. 

While this study demonstrates the effectiveness of FCDI for phosphate removal from synthetic wastewater, the complexity of real wastewater poses additional challenges. The presence of competing ions such as ammonium (NH ₄⁺ ), calcium (Ca2 ⁺ ), and magnesium (Mg2 ⁺ ) could reduce phosphate removal efficiency through competition for adsorption sites, precipitation reactions (e.g., calcium phosphate formation), and electrostatic interactions. Additionally, organic matter and suspended solids present in real wastewater could lead to membrane fouling, further reducing system performance. Future research should focus on enhancing FCDI performance with real wastewater by developing strategies to

<!-- page 22 -->
F. N. Alphonce et al. 

**33** Page 22 of 25 

mitigate the effects of competing ions and optimizing system parameters for improved phosphate selectivity. Further studies should also address the long-term stability of the electrodes, membrane fouling control, and the regeneration efficiency of flow electrodes under continuous operation. Overcoming these challenges will be essential for advancing FCDI technology toward practical applications in wastewater treatment and nutrient recovery. 

**Supplementary Information** The online version contains supplementary material available at https:// doi. org/ 10. 1007/ s40710- 025- 00770-6. 

**Acknowledgements** The author would like to acknowledge Natural Science and Engineering Research Council of Canada (NSERC) and Global Affairs Canada Scholarship (GAC) for Furaha Ndeki Alphonce for financial support. 

**Author Contributions** All authors contributed to the study conception and design. Conceptualization, methodology, and supervision were made by Hassan Gomaa and Madhumita Ray. Material preparation, data collection, and analysis were made by Furaha Alphonce and Salil Mathew. The manuscript was written by Furaha Alphonce and Salil Mathew and all authors commented on the manuscript. 

**Funding** This work was supported by Natural Science and Engineering Research Council of Canada (NSERC). 

**Data Availability** No datasets were generated or analysed during the current study. 

## **Declarations** 

**Competing Interests** The authors declare no competing interests. 

## **References** 

- Al-Rajabi MM, Abumadi FA, Laoui T, Atieh MA, Khalil KA (2024) Capacitive deionization for water desalination: Cost analysis, recent advances, and process optimization. J Water Proc Eng 58:104816. https:// doi. org/ 10. 1016/j. jwpe. 2024. 104816 

- Arbuzov AB, Muromtsev IV, Rezanov IV, Trenikhin MV, Lavrenov AV (2024) Influence of the structure of carbon black on its electrical conductivity and adsorption properties. J Mater Sci 59(37):17517–17530. https:// doi. org/ 10. 1007/ s10853- 024- 10245-y 

- Askari M, Rajabzadeh S, Tijing L, Shon HK (2024) Advances in capacitive deionization (CDI) systems for nutrient recovery from wastewater: Paving the path towards a circular economy. Desalination 583:117695. https:// doi. org/ 10. 1016/j. desal. 2024. 117695 

- Assad MEH, Bani-Hani E, Al-Sawafta I, Issa S, Hmida A, Gupta M, Atiqure RS, Hidouri K (2020) Applications of nanotechnology in membrane distillation: a review study. Desalin Water Treat 192:61–77. https:// doi. org/ 10. 5004/ dwt. 2020. 25821 

- Bian Y, Chen X, Ren ZJ (2020) pH Dependence of Phosphorus Speciation and Transport in Flow-Electrode Capacitive Deionization. Env Sci Technol 54(14):9116–9123. https:// doi. org/ 10. 1021/ acs. est. 0c018 36 

- Chelladurai SJS, K M, Ray AP, Upadhyaya M, Narasimharaj V, S G (2021) Optimization of process parameters using response surface methodology: A review. Mater. Today: Proceedings 37: 1301-1304. https:// doi. org/ 10. 1016/j. matpr. 2020. 06. 466 

- Cho Y, Yoo C-Y, Lee SW, Yoon H, Lee KS, Yang S, Kim DK (2019) Flow-electrode capacitive deionization with highly enhanced salt removal performance utilizing high-aspect ratio functionalized carbon nanotubes. Water Res 151:252–259. https:// doi. org/ 10. 1016/j. watres. 2018. 11. 080 

- Deng Y, Li M, Zhang Z, Liu Q, Jiang K, Tian J, Zhang Y, Ni F (2021) Comparative study on characteristics and mechanism of phosphate adsorption on Mg/Al modified biochar. J Environ Chem Eng 9(2):105079. https:// doi. org/ 10. 1016/j. jece. 2021. 105079

<!-- page 23 -->
Page 23 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

- Doornbusch G, Dykstra J, Biesheuvel P, Suss M (2016) Fluidized bed electrodes with high carbon loading for water desalination by capacitive deionization. J Mater Chem A 4(10):3642–3647. https:// doi. org/ 10. 1039/ C5TA1 0316A 

- Georg S, Puari AT, Hanantyo MPG, Sleutels T, Kuntke P, ter Heijne A, Buisman CJN (2023) Low-energy ammonium recovery by a combined bio-electrochemical and electrochemical system. Chem Eng J 454:140196. https:// doi. org/ 10. 1016/j. cej. 2022. 140196 

- Guo Y, Cai C, Liu J, Peng K, Huang X (2024) Enhanced ammonium removal and recovery from wastewater using an innovative redox-active flow electrode: The significant role of redox charge compensation and hydrogen bond network reconstruction. Chem Eng J 485:150027. https:// doi. org/ 10. 1016/j. cej. 2024. 150027 

- He Y, Zhang X, Zuo K, Yang F, Gao T, Liang P (2022) Highly efficient and selective extraction of phosphorous from wastewater as vivianite in a strategically operated four-chamber flow electrode capacitive deionization. Desalination 544:116089. https:// doi. org/ 10. 1016/j. desal. 2022. 116089 

- He X, Chen W, Sun F, Jiang Z, Li B, Li X-y, Lin L (2023) Enhanced NH4+ Removal and Recovery from Wastewater Using Na-Zeolite-based Flow-Electrode Capacitive Deionization: Insight from Ion Transport Flux. Environ Sci Technol 57(23):8828–8838. https:// doi. org/ 10. 1021/ acs. est. 3c022 86 

- Hwang I, Lee D, Jung Y, Park K, Jung Y-G, Kim D, Cho G-H, Jeon S-i, Byeun Y-k, Paik U, Yang S, Song T (2021) Cross Effect of Surface Area and Electrical Conductivity for Carbonaceous Materials in Flowelectrode Capacitive Mixing (F-CapMix) and Flow-electrode Capacitive Deionization (FCDI): Solidlike Behavior of Flow-electrode. ACS Sustain Chem Eng 9(40):13514–13525. https:// doi. org/ 10. 1021/ acssu schem eng. 1c044 19 

- Ighalo JO, Iwuozor KO, Igwegbe CA, Adeniyi AG (2021) Verification of pore size effect on aqueousphase adsorption kinetics: A case study of methylene blue. Colloids Surf : Physicochem Eng Asp 626:127119. https:// doi. org/ 10. 1016/j. colsu rfa. 2021. 127119 

- Jamali Keikha A, Behzadmehr A, Ebrahimi A, Kaykhaii M, Fanaei Sheikholeslami T (2024) Comprehensive investigation of capacitive deionization cells by response surface methodology. Desalin Water Treat 318:100352. https:// doi. org/ 10. 1016/j. dwt. 2024. 100352 

- Li D, Ning X-A, Li Y, Zhang J (2020) Nanoarchitectured reduced graphene oxide composite C 2 N materials as flow electrodes to optimize desalination performance. Environ Sci: Nano 7(7):1980–1989. https:// doi. org/ 10. 1039/ D0EN0 0249F 

- Li Y, Yong T, Qi J, Wu J, Lin R, Chen Z, Li J (2023) Enhancing the electronic and ionic transport of flow-electrode capacitive deionization by hollow mesoporous carbon nanospheres. Desalination 550:116381. https:// doi. org/ 10. 1016/j. desal. 2023. 116381 

- Li Y, Yang J, Zhang Z, Yuan J (2024) Optimization of phosphorus adsorption on honeycomb briquette ash by application of response surface methodology. Desalin Water Treat 317:100224. https:// doi. org/ 10. 1016/j. dwt. 2024. 100224 

- Liu F, Coronell O, Call DF (2020) Effect of cross-chamber flow electrode recirculation on pH and faradaic reactions in capacitive deionization. Desalination 492:114600. https:// doi. org/ 10. 1016/j. desal. 2020. 114600 

- Liu M, Waugh J, Babu SK, Spendelow JS, Kang Q (2022) Numerical modeling of ion transport and adsorption in porous media: A pore-scale study for capacitive deionization desalination. Desalination 526:115520. https:// doi. org/ 10. 1016/j. desal. 2021. 115520 

- Luo K, Niu Q, Zhu Y, Song B, Zeng G, Tang W, Ye S, Zhang J, Duan M, Xing W (2020) Desalination behavior and performance of flow-electrode capacitive deionization under various operational modes. Chem Eng J 389:124051. https:// doi. org/ 10. 1016/j. cej. 2020. 124051 

- Ma X, Song X, Yu Z, Li S, Wang X, Zhao L, Zhao L, Xiao Z, Qi C, Ning G, Gao J (2019) S-doping coupled with pore-structure modulation to conducting carbon black: Toward high mass loading electrical double-layer capacitor. Carbon 149:646–654. https:// doi. org/ 10. 1016/j. carbon. 2019. 04. 110 

- Ma J, Zhang C, Yang F, Zhang X, Suss ME, Huang X, Liang P (2020) Carbon Black Flow Electrode Enhanced Electrochemical Desalination Using Single-Cycle Operation. Environ Sci Technol 54(2):1177–1185. https:// doi. org/ 10. 1021/ acs. est. 9b048 23 

- Ma J, Chen L, Yu F (2024) Environmental applications and perspectives of flow electrode capacitive deionization (FCDI). Separ Purif Technol 335:126095. https:// doi. org/ 10. 1016/j. seppur. 2023. 126095 

- Moschona A, Kostoglou M, Karabelas AJ (2022) Mass Transfer Characteristics of Haemofiltration Modules: Experiments and Modeling. Membranes 12(1):62. https:// doi. org/ 10. 3390/ membr anes1 20100 62 

- Mourshed M, Niya SMR, Ojha R, Rosengarten G, Andrews J, Shabani B (2021) Carbon-based slurry electrodes for energy storage and power supply systems. Energy Storage Mater 40:461–489. https:// doi. org/ 10. 1016/j. ensm. 2021. 05. 032

<!-- page 24 -->
F. N. Alphonce et al. 

Page 24 of 25 

**33** 

Ren Y, Zheng W, Duan X, Goswami N, Liu Y (2022) Recent advances in electrochemical removal and recovery of phosphorus from water: A review. Environ Functional Mater 1(1):10–20. https:// doi. org/ 10. 1016/j. efmat. 2022. 04. 003 Rommerskirchen A, Ohs B, Hepp KA, Femmer R, Wessling M (2018) Modeling continuous flow-electrode capacitive deionization processes with ion-exchange membranes. J Membr Sci 546:188–196. https:// doi. org/ 10. 1016/j. memsci. 2017. 10. 026 

Rommerskirchen A, Linnartz CJ, Egidi F, Kendir S, Wessling M (2020) Flow-electrode capacitive deionization enables continuous and energy-efficient brine concentration. Desalination 490:114453. https:// doi. org/ 10. 1016/j. desal. 2020. 114453 

- Santos AM, Wong A, Cincotto FH, Moraes FC, Fatibello-Filho O (2019a) Square-wave adsorptive anodic stripping voltammetric determination of norfloxacin using a glassy carbon electrode modified with carbon black and CdTe quantum dots in a chitosan film. Microchim Acta 186:1–10. https:// doi. org/ 10. 1007/ s00604- 019- 3268-1 

- Santos AM, Wong A, Cincotto FH, Moraes FC, Fatibello-Filho O (2019b) Square-wave adsorptive anodic stripping voltammetric determination of norfloxacin using a glassy carbon electrode modified with carbon black and CdTe quantum dots in a chitosan film. Microchim Acta 186(3):148. https:// doi. org/ 10. 1007/ s00604- 019- 3268-1 

- Shi C, Wang H, Li A, Zhu G, Zhao X, Wu F (2023) Process model for flow-electrode capacitive deionization for energy consumption estimation and system optimization. Water Res 230:119517. https:// doi. org/ 10. 1016/j. watres. 2022. 119517 

- Shin Y-U, Lim J, Boo C, Hong S (2021) Improving the feasibility and applicability of flow-electrode capacitive deionization (FCDI): Review of process optimization and energy efficiency. Desalination 502:114930. https:// doi. org/ 10. 1016/j. desal. 2021. 114930 

- Shocron AN, Atlas I, Suss ME (2022) Predicting ion selectivity in water purification by capacitive deionization: Electric double layer models. Curr Opin Colloid Interface Sci 60:101602. https:// doi. org/ 10. 1016/j. cocis. 2022. 101602 

- Siciliano A, Limonti C, Curcio GM, Molinari R (2020) Advances in struvite precipitation technologies for nutrients removal and recovery from aqueous waste and wastewater. Sustainability 12(18):7538. https:// doi. org/ 10. 3390/ su121 87538 

- Song J, Zhao X, Liu R, Wang Y, Zhu D, Wang X, Jiang K, Wu D (2025) Simultaneous removal and recovery of ammonium and phosphate ions using flow electrode capacitive deionization through the struvite generation mechanism. Separ Purif Technol 358:130395. https:// doi. org/ 10. 1016/j. seppur. 2024. 130395 

- Tang K, Yiacoumi S, Li Y, Gabitto J, Tsouris C (2020) Optimal conditions for efficient flow-electrode capacitive deionization. Separ Purif Technol 240:116626. https:// doi. org/ 10. 1016/j. seppur. 2020. 116626 

- Tauk M, Sistat P, Habchi R, Cretin M, Zaviska F, Bechelany M (2025) Exploring flow-electrode capacitive deionization: An overview and new insights. Desalination 597:118392. https:// doi. org/ 10. 1016/j. desal. 2024. 118392 

- Tran NAT, Khoi TM, Phuoc NM, Jung HB, Cho Y (2022) A review of recent advances in electrode materials and applications for flow-electrode desalination systems. Desalination 541:116037. https:// doi. org/ 10. 1016/j. desal. 2022. 116037 

- Usman MO, Aturagaba G, Ntale M, Nyakairu GW (2022) A review of adsorption techniques for removal of phosphates from wastewater. Water Sci Technol 86(12):3113–3132. https:// doi. org/ 10. 2166/ wst. 2022. 382 

- Velusamy K, Periyasamy S, Kumar PS, Vo D-VN, Sindhu J, Sneka D, Subhashini B (2021) Advanced techniques to remove phosphates and nitrates from waters: a review. Environ Chem Lett 19:3165–3180. https:// doi. org/ 10. 1007/ s10311- 021- 01239-2 

- Wang Y, Kuntke P, Saakes M, van der Weijden RD, Buisman CJN, Lei Y (2022) Electrochemically mediated precipitation of phosphate minerals for phosphorus removal and recovery: Progress and perspective. Water Res 209:117891. https:// doi. org/ 10. 1016/j. watres. 2021. 117891 

- Wang C, Li R, Xu Y, Ma Z, Qiu Y, Wang C, Ren L-F, Shao J (2024) Effective electrosorption and recovery of phosphorus by capacitive deionization with a covalent organic framework-membrane coating electrode. Desalination 570:117088. https:// doi. org/ 10. 1016/j. desal. 2023. 117088 

- Wang H, Shi C, Zhu G, He K, Tang K (2025) Two-Phase flow model-driven optimization of charge percolation in flow-electrode capacitive deionization. Water Res 276:123283. https:// doi. org/ 10. 1016/j. watres. 2025. 123283 

- Xu X, Wang M, Liu Y, Lu T, Pan L (2017) Ultrahigh Desalinization Performance of Asymmetric FlowElectrode Capacitive Deionization Device with an Improved Operation Voltage of 1.8 V. ACS Sustain Chem Eng 5(1):189–195. https:// doi. org/ 10. 1021/ acssu schem eng. 6b012 12

<!-- page 25 -->
Page 25 of 25 **33** 

Nutrient Recovery Using Short‑Circuited Closed Cycle (SCC)… 

- Xu L, Yu C, Tian S, Mao Y, Zong Y, Zhang X, Zhang B, Zhang C, Wu D (2021) Selective Recovery of Phosphorus from Synthetic Urine Using Flow-Electrode Capacitive Deionization (FCDI)-Based Technology. ACS ES&T Water 1(1):175–184. https:// doi. org/ 10. 1021/ acses twater. 0c000 65 

- Xu X, Pan L (2023) Flow-electrode Capacitive Deionization. In: Capacitive Deionization (Vol. 32, pp. 0). Royal Soc Chem https:// doi. org/ 10. 1039/ bk978 18391 65528- 00224 

- Yang S, Kim H, Jeon S-i, Choi J, Yeo J-g, Park H-r, Jin J, Kim DK (2017) Analysis of the desalting performance of flow-electrode capacitive deionization under short-circuited closed cycle operation. Desalination 424:110–121. https:// doi. org/ 10. 1016/j. desal. 2017. 09. 032 

- Yang X, Wan Y, Zheng Y, He F, Yu Z, Huang J, Wang H, Ok YS, Jiang Y, Gao B (2019) Surface functional groups of carbon-based adsorbents and their roles in the removal of heavy metals from aqueous solutions: A critical review. Chem Eng J 366:608–621. https:// doi. org/ 10. 1016/j. cej. 2019. 02. 119 

- Yang F, He Y, Rosentsvit L, Suss ME, Zhang X, Gao T, Liang P (2021) Flow-electrode capacitive deionization: A review and new perspectives. Water Res 200:117222. https:// doi. org/ 10. 1016/j. watres. 2021. 117222 

- Yang F, Chen S, Liang S, Wen M, Quan J, Shi X, Yuan S, Duan H, Yu W, Huang L, Yang J (2024) Efficient phosphorus recovery from simulated phosphoric acid wastewater using a tailored dual-module flow electrode capacitive deionization (FCDI) strategy. Resour Conserv Recycl 211:107867. https:// doi. org/ 10. 1016/j. resco nrec. 2024. 107867 

- Ye Y, Ngo HH, Guo W, Liu Y, Li J, Liu Y, Zhang X, Jia H (2017) Insight into chemical phosphate recovery from municipal wastewater. Sci Total Environ 576:159–171. https:// doi. org/ 10. 1016/j. scito tenv. 2016. 10. 078 

- Yu F, Yang Z, Cheng Y, Xing S, Wang Y, Ma J (2022) A comprehensive review on flow-electrode capacitive deionization: Design, active material and environmental application. Separ Purif Technol 281:119870. https:// doi. org/ 10. 1016/j. seppur. 2021. 119870 

- Zhang J, Tang L, Tang W, Zhong Y, Luo K, Duan M, Xing W, Liang J (2020) Removal and recovery of phosphorus from low-strength wastewaters by flow-electrode capacitive deionization. Separ Purif Technol 237:116322. https:// doi. org/ 10. 1016/j. seppur. 2019. 116322 

- Zhang C, Ma J, Wu L, Sun J, Wang L, Li T, Waite TD (2021) Flow Electrode Capacitive Deionization (FCDI): Recent Developments, Environmental Applications, and Future Perspectives. Environ Sci Technol 55(8):4243–4267. https:// doi. org/ 10. 1021/ acs. est. 0c065 52 

- Zhang J, Xu B, Wang Z, Gan Y, Chen Z, Zhang Z, Jiang K, Han Z, Zhang K, Yang W (2024) Efficient phosphorus removal from ultra-low concentration wastewater by flow-electrode capacitive deionization. Separ Purif Technol 341:126973. https:// doi. org/ 10. 1016/j. seppur. 2024. 126973 

**Publisher’s Note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law.
