<!-- page 1 -->
Bioresource Technology 419 (2025) 132048 



<!-- Start of picture text -->
tA<br>HOARSE,<br>= ..p<br><!-- End of picture text -->

~~3~~ Contents lists available at ScienceDirect 

# Bioresource Technology 

journal homepage: www.elsevier.com/locate/biortech 

Flow-electrode capacitive deionization for enhanced selective separation of ammonia, phosphorus, and caproate from sewage sludge fermentation: Performance and mechanistic insights<sup>☆</sup> 



<!-- Start of picture text -->
=<br><!-- End of picture text -->

Huimin Sun<sup>a</sup> , Pengyao Wang<sup>b</sup> , Xuedong Zhang<sup>a,b,*</sup> © , Bo Wu<sup>b</sup> , Minhua Cui<sup>a,c</sup> , Hongbo Liu<sup>a</sup> , Mustafa Evren Ersahin<sup>d,e</sup> , Hale Ozgun<sup>d,e</sup> , He Liu<sup>a,c,*</sup> 

a _School of Environment and Ecology, Jiangnan University, Wuxi 214122 China_ b _Pen Yao Environmental Protection Company, Yixin 214214 China_ 

c _Jiangsu Collaborative Innovation Center of Water Treatment Technology and Material, Suzhou University of Science and Technology, Suzhou 215011 China_ d _Istanbul Technical University, Civil Engineering Faculty, Environmental Engineering Department, Ayazaga Campus, Maslak 34469 Istanbul, Turkey_ e _National Research Center on Membrane Technologies, Istanbul Technical University, Ayazaga Campus, Maslak 34469 Istanbul, Turkey_ 

### H I G H L I G H T S 

### G R A P H I C A L A B S T R A C T 

- Increase of concentration gradient in boundary layer promoted the migration of ions. 

- Manipulating the forms of NH+4 and H2PO4− by adjusting pHs enhanced their removal. 

- Caproate was more easily adsorbed on carbon than acetate, hindering its separation. 

- Selective separation of NH4+ /caproate by FCDI from fermentation broth was evident. 



<!-- Start of picture text -->
Schematic diagram of ion separation mechanism Ts2 [SoeomeSass<br>=a == | ass, co a,<br>| Pn Nye Separationoften from fermentation iid<br>ailmE: "am En Experiments :<br><!-- End of picture text -->

### A R T I C L E I N F O 

### A B S T R A C T 

_Keywords:_ Electrochemical process Caproate concentration Ionic competition CFD simulation Continuous operation 

Caproic acid has broad applications and can be produced from activated sludge via fermentation, but its quality is hindered by ammonia (NH4+-N) and reactive phosphorus (RP) in the fermentation broth. However, flowelectrode capacitive deionization (FCDI), a novel ion separation technology that operates continuously without secondary pollution seems to be an efficient process that separates the ions. The results showed that at pH 5.0, the majority of N and P presented as NH+4 and H2PO4- , with removal efficiencies of 59.5 % for NH+4 -N, 49.5 % for RP, and 17.4 % for caproate. Higher caproate concentrations increased boundary layer thickness, thereby promoting caproate transport to compensate for the ions consumed. The anion exchange membrane exhibited stronger rejection of divalent phosphate than acetate and caproate, resulting in lower HPO24− 

- ☆ This article is part of a special issue entitled: ‘IWA AD18 (2024)’ published in Bioresource Technology. 

- Corresponding authors. 

_E-mail addresses:_ xuedong.zhang@jiangnan.edu.cn (X. Zhang), liuhe@jiangnan.edu.cn (H. Liu). 

https://doi.org/10.1016/j.biortech.2025.132048 

Received 9 October 2024; Received in revised form 30 December 2024; Accepted 7 January 2025 Available online 8 January 2025 

0960-8524/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

<!-- page 2 -->
_H. Sun et al._ 

_Bioresource Technology 419 (2025) 132048_ 

selectivity. The FCDI holds potential as a viable technology for resource recovery from fermentation broth, offering an alternative method in bioprocessing applications. 

## **1. Introduction** 

With approximately 300 million tons of sludge produced annually worldwide and increasing energy demands due to population growth, addressing this issue is paramount (Song et al., 2024). Anaerobic digestion (AD) plays a pivotal role in extracting bioenergy and resources from sludge (Li et al., 2023a). Nevertheless, anaerobic fermentation can also yield various other energy compounds in the liquid phase, for instance, fatty acids. Medium chain fatty acids (MCFAs) offer broader applications and higher value, compared to volatile fatty acids (VFAs). Caproic acid (a typical MCFA) serves as a precursor for the production of biofuels, antibacterial agents, biopolymer, and livestock feed additives (Tang et al., 2023; Yang et al., 2023). The fermentation broth usually contains soluble chemical oxygen demand (SCOD, the main components of VFAs, proteins, and carbohydrates), total nitrogen (TN), and total phosphorus (TP) (Liu et al., 2018). The high concentrations of ammonia (NH4+-N) and reactive phosphorus (RP) commonly are synchronously produced in AD processes, which are not conducive to acidogenic fermentation and the quality of caproic acid (Song et al., 2025). Besides, NH4+-N and RP can be used as agricultural fertilizers and industrial raw materials (Li et al., 2023b). Caproic acid, NH+4 -N, and RP in the fermentation broth have potential applications in resource recovery and regeneration, highlighting the need for exploration of effective separation methods. 

Presently, various separation technologies are used for recovery nutrients, such as electrodialysis, ion exchange, forward osmosis (FO), and other membrane-based technologies (Domingos et al., 2018; Karanasiou et al., 2023; Kim et al., 2023; Zhu et al., 2023). However, these technologies often encounter challenges related to strict operating conditions and elevated energy consumption. In the context of flow electrode capacitive deionization (FCDI) systems, ions in spacer chamber are transmitted through ion exchange membranes into electrode chambers with a voltage of 1.2 V often applied (Shin et al., 2021). Upon mixing a slurry of activated carbon in external mixing device, ions in double electrical layers (DELs) are released through electric neutralization reactions, achieving the regeneration of activated carbon (Zhang et al., 2023). The FCDI system has demonstrated its utility in nutrient recovery, in which NH+4 -N in municipal wastewaters was concentrated by nearly 20 times via the FCDI system (Fang et al., 2018). Wu et al. indicated that the FCDI system was proven to be a feasible approach to separate acetate in spacer chamber and recover P in anode chamber in the isolated-closed-cycle (ICC) mode, in which ammonia was absent (Wu et al., 2023). The previous study (Sun et al., 2023a) mainly focused on the impacts of the speciation of ammonia, phosphate and acetate under various pHs on the ion separation performance of the FCDI system and deciphered the competitive mechanisms among the ions. The studies above mainly mimicked fermentation broth from short-chain fatty acids (SCFAs) fermentation process. However, to date, there seems to be few studies on the performance and mechanisms involved in the FCDI process treating fermentation liquids from an MCFA-producing process, which presents a substantially different profile of fatty acid species. 

Thus, this current study mainly examined the separation performance and mechanisms involved in the FCDI system treating a fermentation liquid rich in caproate. A thorough grasp of ion concentration, ion forms, and competitive mechanisms among ions, is imperative for optimal FCDI system performance. Furthermore, concentration variations significantly influence ion transport disparity between solution and membrane, leading to polarization primarily at the membrane surface, a key constraint in ion removal. Therefore, utilizing the NernstPlanck theory, constructing model and conducting numerical simulations enables the assessment of concentration and complex species 

effects on ion flux mechanisms, which is thus far rarely investigated in the FCDI systems. 

This study investigated the impacts of fluctuations in caproate concentration on nutrient separation. The forms of NH+4 -N, RP, and caproate in feed solutions under various pH conditions were further discerned to assess their impacts on deionization performance. A model to analyze the effects of different concentrations on ion flux through ion exchange membranes in the spacer chamber using the computational fluid dynamics (CFD) was developed. This study comprehensively compared the removal efficiencies of acetate and caproate and further employed CFD to analyze the migration of the ions. The performance of the FCDI system involved in the treatment of the fermentation broth derived from anaerobic fermentation of waste activated sludge was also examined. 

## **2. Materials and methods** 

## _2.1. Materials_ 

Ammonium chloride (NH4Cl, CAS no: 12125–02-9, MW 53.5, ≥99.5 %), disodium hydrogen phosphate (Na2HPO4, CAS no: 7558–79-4, MW 142.0, ≥99 %), sodium acetate (CH3COONa, CAS no: 127–09-3, MW 82.0, ≥99 %) and sodium caproate (C6H11NaO2, CAS no: 10051–44-2, MW 138.1, ≥99 %) were purchased from Sinopharm Chemical Reagent Co., Ltd. Activated carbon (YEC-8A, Yihuan Tansu, China) with averaged particle size of 10 μm and deionized water were stirred at ambient temperature for 12 h to prepare electrode slurry (4 wt% of the activated carbon). Anion exchange membrane (AEM) and cation exchange membrane (CEM) were purchased from membranes Inc (Hangzhou Huamo Tech, China). 

## _2.2. Setup and deionizing performance evaluation of FCDI system_ 

Fig. 1a illustrates the schematic diagram of the FCDI system. The device, with a multi-layer structure facilitated the separation of ions from spacer chamber into electrode chamber. The feed solution and electrode slurry were homogeneously mixed through a magnetic stirrer (E500, Sen Long, China). Online monitoring and recording of a conductivity and pH of the feed solution were carried out via a conductivity meter (DDG-33, INESA, China) and a pH meter (PHG-21C, INESA, China), respectively. A constant voltage DC power (MN-1003A, Zhaoxin, China) maintained a voltage of 1.2 V, while a recorder (SIN-R200T, Sinomeasure, China) acquired the current. The spacer chamber, consisting of a 0.5 cm-thick spacer and ion exchange membranes on both sides (Fig. 1a), facilitated circulation of the feed solution via peristaltic pumps (BT100-1L, Longer). The graphite electrode plates inside were carved with serpentine flow channels (width 0.3 cm and depth 0.3 cm, total length 60 cm) to allow the circulation of electrode slurry in the short-circuit closed-cycle (SCC) mode (Fig. 1a). A silicone gasket was used to prevent leakage of water in the device (Fig. 1b). 

Mimicked fermentation liquid was prepared based on the ion concentrations in the actual fermentation broth (see supplementary materials). The mimicked fermentation liquids for assessing the deionization performances of the FCDI system consisted of Na2HPO4 (145 mg P/l), NH4Cl (500 mg N/l), and C6H11NaO2 (1500–4500 mg C/l). These solutions were prepared using deionized water (18.3 MΩ / cm<sup>2</sup> ). The pH of the mimicked fermentation liquids was adjusted to 5.0–9.0 using HCl (1 M) and NaOH (1 M) to investigate the effect of ion form on deionization performance. To compare the deionization performance of the FCDI system, feed solutions that consisted of C2H3O2Na (1500 mg C/l) and C6H11NaO2 (1500 mg C/l) were prepared, i.e. acetate and caproate at the same molar concentration, respectively. To assess the continuity and 

2

<!-- page 3 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al.                                                                                                                                                                                                                                     Bioresource Technology_ 

feasibility of the FCDI system, a continuous operation was carried out using a mimicked fermentation liquid comprising NH4+-N (500 mg N/l), RP (145 mg P/l), and caproate (3000 mg C/l) at a pH of 5.0. The mimicked fermentation liquid was replaced every 10 h and electrode slurry continuously circulated for 30 h. Concentrations of ions in the mimicked fermentation liquid were analyzed every 2 h. 

The removal performance of ions in anaerobic fermentation broth derived from waste activated sludge by FCDI system was investigated. The fermentation broth of waste activated sludge is referred the previous work (Liu et al., 2018). The fermentation broth was taken after centrifugation at 8000 rpm for 10 min. Afterwards, the supernatant was filtered through a 0.5 um organic filter membrane. The NH+4 -N, RP, acetate, and caproate in the filtrate of fermentation broth were detected (see supplementary materials). The FCDI system was operated for 12 h to study the separation performance of nutrients and caproate in filtrate of fermentation broth. 

## _2.3. Calculations and analytical methods_ 

Detailed analytical methods for NH+4 -N, RP, and caproate are referenced to previous study (Sun et al., 2023b). NH+4 -N was measured via Phenol-Hypochlorate Colorimetry (DR6000 analyzer, Hach, USA). RP was measured via Mo-Sb Anti-Spectrophotometer (DR6000 analyzer, Hach, USA). The concentrations of organic acids, such as caproate and acetate, were analyzed using a gas chromatograph (GC-2010, SHIMADZU, Japan). All the parameters of samples aforementioned were analyzed in triplicate and standard deviation was calculated to present the errors of the analyses. The chemical functional group and atomic composition of the activated carbon were measured by X-ray photoelectron spectroscopy (XPS, Thermo Kalpha, UK). 

In the equivalent one-dimensional model, the flowing electrode was approximated as an electrode plate with low conductivity (Li et al., 2020). The migration and distribution of ions in the channel were calculated using the following equations (Zourmand et al., 2015). The simulations were performed using COMSOL 6.1.0.252 software with the finite element method (FEM) (Cheng et al., 2022). The parameters of model geometry were listed in Table 1. 

**Table 1** 

The parameters used in simulation of COMSOL Multiphysics. 

|Parameter|Value|
|---|---|
|Total potential of the system (Φ)|1.2 (V)|
|Temperature (T)|298.2 (K)|
|Flow velocity of the feed solution (Vin)|1.9× 10<sup>-2</sup>(m/s)|
|Length of the cell (L)|100.0 (mm)|
|Width of the spacer chamber (H)|5.0 (mm)|
|Width of the IEMs (D)|4.5× 10<sup>-1</sup>(mm)|
|Inlet caproate concentration (c0,1)|1500.0, 3000.0, 4500.0<br>(mg C/L)|
|Inlet NH4<br>+-N concentration (c0,2)|500.0 (mg N/L)|
|Inlet RP concentration (c0,3)|145.0 (mg P/L)|



Note:<sup>a</sup> The initial concentration of caproate (c0,1) along with other parameters above was fed to the model in each simulation. 

The model was constructed using the Nernst-Planck equation for calculation the ions fluxs Eq. (1). According to Faraday’s law, the molar flux was multiplied by the species’ charge, and then the results were summed to calculate the current density Eq. (2). The law of conservation of current was used to calculate the distribution of electrolyte potential Eq. (3). 







where the flux and the concentration of species _i_ were _Ni_ (mol/m<sup>2</sup> ⋅s) and _ci_ (mol/m<sup>3</sup> ), respectively. Diffusion coefficient was _Di_ (m<sup>2</sup> /s). Species charge number, species mobility, electrolyte potential and fluid velocity vector were _zi_ , _umob_ (s⋅mol/kg), _φ_ and _v_ (m/s), respectively. The Faraday constant was _F_ (96,485C/mol). The current density was _i_ (A/ m<sup>2</sup> ). 

In the developed model, it was assumed that the ion exchange membrane was operated in an ideal state, permitting the selective 



<!-- Start of picture text -->
(a) Potentiostat (b) ————<br>|<br>———————————| 4 “)<br>, |<br>Data record S 3<br>a .\—— N |X ><br>KN i} |Z 4<br>re<br>Feed {A | | a<br>oe solution Electrode 2 b<br>pH meter slurry — | | | (O}<br>Magnetic stirrer<br><!-- End of picture text -->

**Fig. 1.** Schematic diagram of (a) Flow-electrode capacitive deionization device, (b) detailed structure: (1) and (6) graphite electrode plates carved with serpentine flow channels, (2) silicone gasket preventing water leakage from the device, (3) cation exchange membrane, (4) spacer chamber of acrylic sheet, and (5) cation exchange membrane. 

3

<!-- page 4 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al.                                                                                                                                                                                                                                     Bioresource Technology_ 

permeation of counter-ions while completely inhibiting co-ion diffusion. The secondary distribution theory was employed to calculate the current density within the ion exchange membranes. The Ohm’s law was used to analyze the potential drops of the membrane Eq. (4). Besides, the distribution of charge concentration on the membrane surface exhibited discontinuities. The Donnan potential was used to calculate the potential drop across the membranes Eq. (5). The Nernst-Einstein equation was used to analyze the distribution of the ions, their mobility and potential Eqs. (6). 



_φs_ = _φm_ + _RT/F_ ln( _ci,m/ci,s_ ) (5) _umob_ = _Di/_ RT (6) 

where the conductivity of the membranes was _σ_ (S/m). The _m_ and _s_ represent the membrane and free electrolyte. _ci,m_ and _ci,s_ were the ion concentrations, respectively. The gas constant and temperature were R (8.3 J/(mol⋅k)) and T (K). 

## **3. Results and discussions** 

## _3.1. Separation performance of nutrients and caproate in FCDI system_ 

_3.1.1. Influence of caproate on removal of NH_ + _4 -N and reactive phosphorous from feed solutions_ 

The ion concentration in the spacer chamber commonly presents two dominant effects on the membrane interfaces (Chehayeb et al., 2017). Firstly, the migration and diffusion of ions are enhanced by large differences in transmembrane concentration, which require more ions to maintain constant ion transport. The number of ions transported is directly proportional to the current of the system. Besides, a thicker boundary layer at the interface between the solution and the membrane in the spacer chamber can result in the lower ion concentration in the ion depletion layer near the membrane, which increases resistance in the FCDI system (Emine et al., 2009). Therefore, it is of great necessity to explore the main effects of fluctuations in caproate concentration on deionization performance of an FCDI systems. When the caproate concentrations in mimicked fermentation liquids were 1500, 3000, and 4500 mg/L, removal efficiencies of NH+4 -N were 66.5 %, 44.1 %, and 30.6 % at 600 min, respectively (Fig. 2a). Similarly, the removal 

efficiencies of RP were measured as 57.7 %, 43.4 %, and 41.0 % at 600 min, respectively (Fig. 2b). The findings indicated that increasing concentration of caproate in the mimicked fermentation liquids led to a reduction in the removal efficiency of NH+4 -N and RP. Specifically, the removal efficiencies of caproate were 49.2 %, 28.2 %, and 25.7 %, respectively (Fig. 2c). Obviously, the highest removal efficiency of NH+4 - N and RP was observed when the caproate concentration was at 1500 mg/L in the FCDI system. The increase in the concentration of caproate in the mimicked fermentation liquids would intensify the competition among ions with the same charge (Lin et al., 2020). In the FCDI system, caproate and RP migrated to the electrode chamber through the AEM, while Na<sup>+</sup> and NH4+-N migrated to the electrode chamber through the CEM. Therefore, C6H11O- 2 and Na+ were unfavorable for the removal of RP and NH4+-N in the mimicked fermentation liquids. 

Additionally, as the concentration of caproate increased from 1500 to 4500 mg/L, the pH in the mimicked fermentation liquid at 600 min (Fig. 2d) was recorded as 7.5, 8.0, and 7.9, respectively. The results showed a downward trend in the pH range in the liquid. In the previous studies (Zhang et al., 2020; Fang et al., 2018), it was found that the pH in the alkaline feed solution showed a decreasing trend in the FCDI system. As concentration of caproate increased from 1500 to 4500 mg/L in this present study, the pH decreased by 1.5, 1.0, and 1.1 in the liquids, respectively. During the separation process, the hydrolysis reaction of caproate took place (C6H11O- 2 + H2O ⇋ C6H12O2 + OH–). Therefore, compared to the feed solution with 1500 mg/L caproate, the tests with 3000 and 4500 mg/L of caproate presented higher concentrations of C6H11O2over time and thus much higher buffer capacity to the proton loads, i.e. correspondingly higher pH under the conditions. In Fig. 2d, it was observed that the test with the mimicked fermentation liquid of 1500 mg/L caproate had a significantly lower pH at 480 min. Apart from the lower concentration of caproate in the test with 1500 mg/L caproate, the C6H12O2/C6H11O2in the mimicked fermentation liquid with 1500 mg/L was 9 × 10<sup>-4</sup> at 480 min, which was much higher than 3.6 × 10<sup>-4</sup> and 3.5 × 10<sup>-4</sup> in the tests of 3000, and 4500 mg/L caproate at the same time. According to the ionization equilibrium of C6H12O2 (pKa = 1.4 × 10<sup>-5</sup> ), it could be inferred that there was a positive correlation between C6H12O2/C6H11O2and H+. Therefore, the highest ratio of C6H12O2/ C6H11O2in the mimicked fermentation liquid of 1500 mg/L caproate was 9.0 × 10<sup>-4</sup> , corresponding to the lowest pH in Fig. 2d among the three groups over time. 



<!-- Start of picture text -->
@) 59 (b) _19 © oo. @) ys<br>F gq | 1500 mat 3000 mgt ED 4800 mgt ET] a 00 mgt 000 man eso ma | TCE 1500 me 00 mg 500 met<br>razo |f isee g YW rar\é |h | sso3<br>2€2 50. a yoyovy VY &z5 nunHaYy”» aA uyLY y] : 40. pho}HH VyUY 8 8s.<br>e AY i 340 Yo Vo vey Val = AY OY i<br>340 ayhy7 210 Wu ly Fa. a =<br>3 io 7) Z| i yj wif 1} 7) y\ V A Ay | \) ly<br>my£ yo yi e UkVado!Y 4A,elm VyYW) Uli WlVill emla AyoT YOL Ol 80<br>zi /) Vy 4 A 7) y 2wlZBy Vyi 4 44 Y4 ra2°10| /)7 1}7 7AL}i} qHi © 1500 mgt<br>Fri GAUL 2 GILL) e° Lbs LT) | sem<br>oAm0 Ail240 ‘TimeAil34048(in) Ad = IAM10 AU20 TimeWil36080600(min) Ail Wi © U0120 Oe240 Time360480600i)(min) el 18. 7100 200Time300(ein)400 S00 600<br>(Og © « @) 45 (h) 45<br>F,,|coo. ruse Capiz piso r 7g | Benson79 poo 530= | pisopn 70 apne 90. SPHSO Op I<br>A A 7 Pin.| = iss<br>3s Ya | Ea na fy ny) a f || 30.<br>S40 ay Vie = lay Oe WI] Wil] S20 Ets ——<br>3 4 4 yj 33041] Y yy 7} Y 3 2) oo Soa<br>3305 BRvi. isAl YIil 2EAI10m Yi Al VilAGY :z's h Vy# Eos= =<br>wife YA YI YI! 7 Em Yi Wy A] Hi] E Hy 360.<br>Elyzis yVl) yAil Yjdl yjYJ El2 WN 4AW |WW V}AI Aily Hyoe” Ay)yj YJil Vy :Ess:<br>2H)soit WIWil WlI AaAil AUA 201eA YIWi WW)AW AA] Will FEs 1B] WiAl)Al] AilWH Y zBo.<br>of A a 4) 4) 2 olf 2) a as A © id A 4) 4 a 4s<br>120 240360480600.‘Time (in) = 120° (240360480600.‘Tine i) 120 240360480600Time (in) 0 100 200Time300 (in)400 500 600<br><!-- End of picture text -->

**Fig. 2.** Effects of different concentrations of caproate and pH in the feed solutions on the removal of the ions: (a) NH+4 -N, (b) reactive phosphorus, (c) caproate, (d) online monitoring data of pH in the feed solution, (e) NH4+-N, (f) reactive phosphorus, (g) caproate, (h) real time measurements of pH in the feed solutions. 

4

<!-- page 5 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al.                                                                                                                                                                                                                                     Bioresource Technology_ 

_3.1.2. Influence of pH on removal of NH_ + _4 -N, reactive phosphorous, and caproate in feed solutions_ 

The effect of pH of the mimicked fermentation liquid on the removal of NH4+-N, RP, and caproate is crucial in the FCDI system, as it modulates the form of ions by influencing the degree of ionization of ammonia, phosphorus, and caproate. The deionization performance of the FCDI system is intricately linked to the form of ions (Bian et al., 2020). At 600 min, the removal efficiencies of NH+4 -N corresponding to pH of 5.0, 7.0, and 9.0 were found to be 59.5 %, 55.1 %, and 44.1 %, respectively (Fig. 2e). At a pH of 9.0, the proportions of NH+4 and NH3 were 67.0 % and 33.0 %, respectively. However, it is noteworthy that almost 100 % 

of NH4+ were predominated as the species of total ammonia nitrogen (TAN) at a pH of 5.0 and pH 7.0, thereby favoring the removal of NH+4 -N (Chen et al., 2022). Similarly, the removal efficiencies of RP exhibited variations with pH, recording 49.5 %, 47.4 %, and 43.3 %, respectively (Fig. 2f). In the prior study (Sun et al., 2023a), it was observed that 99.0 % of RP at pH 5.0 primarily presented in the form of H2PO-4 . The proportions of H2PO- 4 and HPO42were 61.3 % and 38.7 % at a pH of 7.0. When pH increased to 9.0, the fractions of H2PO- 4 and HPO2- 4 were 1.4 % and 98.6 %, respectively. Additionally, when the charge flux of AEM was constant, the fluxs of monovalent ions were higher than those of divalent ions, consequently contributing to the effective removal of H2PO- 4 at pH 



<!-- Start of picture text -->
Wta ttt trans ges<br>1@) ae =1(b)™1 ooo e eee e eee eprrrx10 |<br>i we ne Ot xe "7 — ei<br>' 108 \ 1 0.09 4 ,548 0.055)0,052) '<br>V wnt 1 0.08 O.04t 45 4<br>' 1 007<br>f 0.065 le 0031, | 448<br>' 0s Heed 446 0.08!i" 4460 |i<br>1 aos rt i 0.05 | nied<br>1 ws) MEM 004 444442 0.047Y 1<br>1 | spcerchamber 1 0.02 0.044 '<br>i on) 1 001 44 0.043:Oe a442 |<br>H ° mt 0 !<br>V8 toe ana 000 one | “0.04 0.020 0.02 0.04 m So n '<br>ttrr titi ttt r tit tlttctr criti tiict “0.005SSSSSSSSSSSSsa00.005 ™<br>To f Gy THERES RSS S SSS SEE Rose ssssaaaaassss<br>1©) ™ o1-m 1(@) 1<br>\ x 105 Ses m =i!1<br>1 (087x 15 | x 1091 0,064 Ff<br>; ' 0.058) | 3 ' 45!<br>1 0.066 on<br>' 1.47 | 0.063; ut'<br>0.062<br>\ 0.065: 1 9.057 19237 | 247 |<br>1 !<br>' 9.061 4.45 1<br>f 0.064 1.45 | 0.056 !Ho95!' Ii<br>1 1<br>i 0.063 1.43 1 0.055) 1 1b.93 1 0.06 | 4.43!<br>' ! '<br>s<br>1 0.062; 1.41 1 0.054 1 1 1<br>' 0.0025 0 0.002525 m !1 0.0025 «0 +~«(0.002s m11 OOS? 0.0025 0 0.0025 Siggm11<br>1<br>H eso ' 4ss0 1<br>' na ro = 13050 i '<br>1 «= '<br>1 Riso Wf } gas I —)\ 1 Z 0as00] 7 1<br>I = 14001 |) \ % 207 \ 12 I 1<br>F | \ 1 900] |)<br>' = isso} | =m isn \ 1 ses0) \ 1E s400 i<br>ea 1 3s an ! '<br>\ 2 1250 ——— srsar |i 1515pe soo]2750 | =erussuse a \I VEE 4300aso. Snsense 1<br>1 cae<br>1 a 1° 2700 an ! '§ Sas 1<br>m 1 4150 me 1<br>11 u1s0-0.0025 -0.001. 0= 0.001.001 0.00.0025 |1 26802600 = ie4100 ma \<br>' coordinacourdlas e t e (m) (a) 1 0.0025 -0.001a1 0 0.0010. 0.0025 Hle0.0025 -0.001coordinate0 0.001 (n) 0.0025 1 1<br>\ eas; oie oe<br>1 &£ Mt ts He ee 15 0.008 = 1<br>1 2 = 0.004, 1E1S 0050.006,os Diffusion x '1I<br>1 hea5 0.001 1 g36 0.003 43 0.004<br>! s 15 0 1 o.oas 1<br>1 ame 1 oot 13 oo '<br>= 9.000 '<br>! 0.i !12 0.0010.000 1em \<br>' -0.0025 -0.00' 1 0 0.001 0.0025 | any;‘0.0025 -0.001 0 0. ey-0.001<br>x-coordinate (tm)<br>[a See ceecerainans tae, eee ---- RaSet@_ eeSe eo 'H<br><!-- End of picture text -->

**Fig. 3.** Simulations of the flow-electrode capacitive deionization system using computational fluid dynamics: (a) model geometry, (b) concentration profile of ions in the spacer chamber, and diagram of enlarged local area of the gray dashed box, (c, d, and e) the concentration of caproate in the feed solution, the ion concentration distribution, ion migration, diffusion, and total ion flux at concentrations of 1500, 3000, and 4500 mg/L, respectively. 

5

<!-- page 6 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al._ 

5.0 (Zhao et al., 2019). As the pH increased from 5.0 to 9.0, removal efficiencies of caproate also elevated from 17.4 %, 24.8 %, to 28.2 %, respectively (Fig. 2g). According to ionization equilibrium calculations, 58.0 % (pH 5.0), 99.0 % (pH 7.0), and 100.0 % (pH 9.0) of caproic acid in the mimicked fermentation liquid were ionized. The results indicated that the pH regulation facilitated ionization of caproic acid, thereby enhancing the removal efficiency of caproate. In the previous study (Sun et al., 2023a), the removal efficiencies of acetate with pH from 5.0 to 9.0 were 28.1 %, 50.5 %, and 49.2 %, respectively. A comparison with the results revealed that removal efficiencies of acetate were higher than those of caproate, and the underlying mechanism of this phenomenon was further elucidated in Section 3.2.2. At 600 min, the pH in the mimicked fermentation liquids were measured as 5.1, 6.9, and 8.2 (Fig. 2h). 

## _3.2. Transport and distribution mechanism of ions in spacer chamber_ 

_3.2.1. Nernst-Planck transport theory for simulation of ion transport in spacer chamber_ 

To simulate the behavior of ion migration in spacer chamber, computational fluid dynamics (CFD) technology was employed. The model geometry encompassed a spacer chamber in the middle, with CEM on the left and AEM on the right (Fig. 3a). The outermost domains represented the electrode chambers, and the feed solution flowed into the spacer chamber from the bottom inlet and outflowed from the top outlet. A segment of mesh used to enhance the accuracy of simulation results and reduce computing time. Fig. 3b depicted variations of ion concentration in the feed solution and the boundary layer that was between the ion exchange membrane and the feed solution. Notably, the migration rate of ion in the ion exchange membrane was greater than that in the solution (Zhu et al., 2020). As a result, the ion concentration in the boundary layer transitioned from high in the solution to low in the ion exchange membrane. The concentration gradient provided necessary power for ion migration and diffusion. 

The concentration profile of caproate in the spacer chamberwas shown in Fig. 3. The membrane charge concentration was 1600 mol/m<sup>3</sup> , and the height of the model geometry was denoted as L. The results indicated that concentration distribution at y = 0 of the boundary layer was higher than that at y = L (Fig. 3). As the caproate concentration varied from 1500 to 4500 mg/L, the thicknesses of boundary layers at y = L were measured as 1.3 × 10<sup>-3</sup> , 1.5 × 10<sup>-3</sup> , and 1.7 × 10<sup>-3</sup> m, respectively (Fig. 3c-e). Furthermore, the thickness of the boundary layer and/or concentration gradient increased gradually from y = 0 to y = L. The rising ion concentration gradient in the boundary layer seemingly provided power for ion migration and diffusion. Fig. 3c-e shows the effect of caproate concentrations on diffusion flux, migration flux, and total flux in the spacer chamber at y = L/2. As the caproate concentration increased from 1500 to 4500 mg/L, the diffusion flux was simulated as 8.3 × 10<sup>-4</sup> , 9.1 × 10<sup>-4</sup> , and 9.4 × 10<sup>-4</sup> mg/(m<sup>2</sup> *s), while the migration flux was presented as 2.8 × 10<sup>-3</sup> , 4.8 × 10<sup>-3</sup> , and 6.7 × 10<sup>-3</sup> mg/(m<sup>2</sup> *s), respectively (Fig. 3c-e). The total fluxes were 3.7 × 10<sup>-3</sup> , 5.7 × 10<sup>-3</sup> , and 7.7 × 10<sup>-3</sup> mg/(m<sup>2</sup> *s), respectively (Fig. 3c-e). Besides, the total flux in the stable state was the sum of migration flux and diffusion flux (Zourmand et al., 2015). With the increase in caproate concentration in the feed solution from 1500 to 4500 mg/L, the concentration of caproate decreased by 738, 846, and 1157 mg/L, respectively (Fig. 2c). According to the Nernst-Planck equation, the ion concentration is positively correlated with ion flux (Zhu et al., 2020). The higher ion concentration increases the thickness of boundary layers, which promotes ion migration and diffusion to compensate for the ions consumed. However, the ion depletion layer resulting from the thicker boundary layer did not significantly inhibit the deionization performance in the FCDI system. Both simulation and experimental results affirmed that increasing concentrations of caproate enhanced its migration and diffusion, promoting the removal of caproate in the spacer chamber. 

## _3.2.2. Comparative analysis of separation performance: Caproate and_ 

_acetate_ 

Anaerobic fermentation represents a promising avenue for the conversion of waste into valuable chemical products, offering substantial potential in resource regeneration. Acetic acid was used as a precursor for the production of adhesives etc. (Martin-Espejo et al., 2022). Compared with acetic acid, caproic acid presents an even wider range of application and higher market value (Wang et al., 2019). Caproic acid is also an essential precursor to manufacture drugs, dyes, antibacterial agents, and fuels, etc. (Li et al., 2024). As such, acetic acid often serves as a substrate for the electrochemical or electrical biochemical synthesis of caproic acid and similar technologies (Zhao et al., 2024). The study delves into the deionization performance and mechanisms governing the separation of acetate and caproate, providing valuable insights into the separation of organic acids within the FCDI system. 

The results unveiled a higher removal efficiency of acetate at 35.1 %, compared to caproate (see supplementary materials). Further analysis of the fluxes of acetate and caproate using CFD at y = L/2 of the boundary layer revealed the total fluxes of 4.5 × 10<sup>-3</sup> and 3.7 × 10<sup>-3</sup> mg/(m<sup>2</sup> *s), respectively (see supplementary materials). The migration fluxes of acetate and caproate were 3.5 × 10<sup>-3</sup> and 2.8 × 10<sup>-3</sup> mg/(m<sup>2</sup> *s), respectively, while the diffusion fluxes of acetate and caproate were 1.0 × 10<sup>-3</sup> and 8.3 × 10<sup>-4</sup> mg/(m<sup>2</sup> *s), respectively (see supplementary materials). Both the experimental observations and simulations implied that acetate exhibited higher removal efficiency compared to caproate. The steric hindrance effect on the membrane surface, induced by the dense multilayers of membrane surface, hindered the transport of larger ions (Chen et al., 2016). Furthermore, the superior deionization performance of acetate over caproate in the FCDI system can be attributed, in part to the smaller molecular size and hydration sphere of acetate compared to caproate (Zhang et al., 2018). The adsorption energies of CH3COO<sup>–</sup> and C6H11O- 2 on activated carbon were − 1.3 × 10-2 eV and − 0.1 eV, respectively (see supplementary materials). The lower adsorption energy of C6H11O2seemingly substantially facilitated its feature being prone to be adsorbed by activated carbon, compared with CH3COO<sup>–</sup> . This feature indicated that acetate was more likely to be desorption on activated carbon than caproate, which promoted the release of adsorption sites and the migration of acetate from the feed solution. In the FCDI system, seemingly the MCFAs such as caproate could not be readily separated from the feed solution, compared with the VFAs such as acetate in the spacer chamber. 

## _3.3. Deionizing performance of FCDI system during continuous operation_ 

The removal efficiencies of NH+4 -N, RP, and caproate exhibited a declining trend with each mimicked fermentation liquid replacement. Removal efficiencies of NH+4 -N were 57.1 %, 48.8 %, and 39.1 % after 10 h, 20 h, and 30 h, respectively (Fig. 4a). Removal efficiencies of RP were 26.1 %, 22.8 %, and 19.4 % after 10 h, 20 h, and 30 h, respectively (Fig. 4a). Removal efficiencies of caproate were 18.0 %, 15.6 %, and 14.7 % after 10 h, 20 h, and 30 h, respectively (Fig. 4a). The decline also was reflected in decreasing conductivity (Fig. 4b). Besides, the pH of the mimicked fermentation liquid shown an upward trend (Fig. 4b). The migration of H<sup>+</sup> to the flowing electrode from acidic feed solution contributed to the rise in pH (Fang et al., 2018). Additionally, the adsorption of ions in flow-electrode impacted the regeneration of activated carbon, evidently resulting in diminished deionization performance of the FCDI system. The element analyses of activated carbon before and after the reaction were characterized by the XPS. The positions of the C 1 s and O 1 s peaks for the activated carbon before and after the operation were slightly different based on the peak heights. The N 1 s and P 2p peaks appeared on the activated carbon after the operation (Fig. 4c). Additionally, the EDS element mapping of activated carbon post the operation evidently implied the adherence of C, P, O, and N to the surface of the activated carbon (Fig. 4d), which most likely were attributed to the NH4+-N, RP, and caproate that were adsorbed in 

6

<!-- page 7 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al.                                                                                                                                                                                                                                     Bioresource Technology_ 



<!-- Start of picture text -->
(a) — (b) 6s00 — 55<br>60 7 © ammonia iM<br>3 A. phosphorus “<br>~3 50 3 3 capreate z 6000 ZX “ a 7)<br>a 9 3 FS a 7 -<br>240 3 Z $500) 4 4 Oo<br>5 3 $ $ ~~ am<br>230 = 5000 Cd 532<br>BS]320 3 B288 28 gatise 08 58 3= 4500 ° a Swz<br>33 x xB o* 8 2* alo<br>E10 Pe: 44 ; E e Fa ;<br>2 Fs_& 5x §7s: ‘s] 4000} 6© 6‘o ao9 5.2<br>0 stage I stage I stage II 2 stage I stage II stage III<br>3500 5.1<br>0 5 10 15 20 25 30 0 5 10 15 2 25 30<br>(c) Time (h) (d) Time (h)<br>00000 Cis pre-reactionpostrescton| Od C<br>3 600000.<br>‘<br>4<br>= 400000<br>Zz<br>2 Ols<br>= 200000 Xt |<br>P2~» | —~__|—<br>0<br>0 200 «400 «600 | 800 1000 1200 1400 350um 350um<br>Binding energy (eV) a 1<br><!-- End of picture text -->

**Fig. 4.** Performance of the flow-electrode capacitive deionization system during a continuous operation: (a) removal efficiency, (b) conductivity and pH in the feed solutions, (c) X-ray Photoelectron Spectroscopy whole survey of activated carbon, (d) Energy-Dispersive X-ray Spectroscopy elemental mapping of activated carbon. 

activated carbon, consequently undermining the deionizing performance of the FCDI system during the continuous operation. The membrane fouling caused by ions seemed to be negligible in the mimicked fermentation liquid. The study (Yu et al., 2021) already indicated that the effect of ion exchange membranes on the separation of ions in synthetic wastewater could be neglected. 

NH4+-N and RP in the flow electrode slurry was studied. The concentrations of NH4+-N and RP in the electrode slurry varied from 500.0 to 365.6 mg/L and from 145.0 to 131.5 mg/L, respectively (see supplementary materials), negatively influencing the regeneration of activated carbon and consequently undermining the overall deionization performance of the FCDI system. 

## _3.4. “Nutrients loss” of feed solution and flow electrode slurry_ 

The evaluation of ion recovery efficiency within the electrode electrolyte (see supplementary materials) highlighted an intriguing observation—fully recovering removed ions from the feed solution into the electrode electrolyte proved challenging. A comprehensive assessment of ion loss in the feed solution was initially conducted within the FCDI system. The feed solution underwent circulation within a beaker via peristaltic pump, and the concentrations of NH+4 -N and RP were analyzed (see supplementary materials). The results indicated a minimal fluctuation with NH+4 -N ranging from 500.0 to 491.2 mg/L and RP from 144.8 to 143.2 mg/L, respectively, illustrating negligible loss in the feed solution (see supplementary materials). 

Subsequently, the porous structure and double electrical layers (DELs) of activated carbon were scrutinized for their impact on ion adsorption within electrode slurry. Despite activated carbon’s adept ion adsorption in the electrode slurry, incomplete neutralization during mixing and the electrostatic adsorption on graphite electrode plates posed challenges to efficient desorption and activated carbon regeneration (Dahiya & Mishra, 2020). Therefore, adsorption performance of 

_3.5. Separation of nutrients and caproate from filtrate of fermentation broth_ 

The supernatant of actual fermentation broth derived from anaerobic fermentation of waste activated sludge was employed as the feed solution of the FCDI system. The effect of complex components in the filtrate of fermentation broth on the separation nutrients and caproate was investigated (Fig. 5). The results showed that the removal efficiencies of NH4+-N were 7.3 % (2 h), 21.4 % (8 h), and 28.2 % (12 h), respectively (Fig. 5a). The removal efficiencies of RP at 2 h, 8 h, and 12 h were 1.8 %, 9.8 %, and 15.2 %, respectively (Fig. 5a). The removal efficiencies of acetate were 7.1 % (2 h), 29.0 % (8 h), and 46.0 % (12 h), respectively (Fig. 5a). The removal efficiencies of caproate were 2.4 % (2 h), 12.3 % (8 h), and 22.4 % (12 h), respectively (Fig. 5a). The results indicated that acetate was preferentially removed, compared with caproate in the FCDI system under the condition. The separation performance of acetate and caproate was compared in Section 3.2.2, which well agreed with the phenomenon observed above. The selectivity of RP to caproate reached 1.0 at 4 h (Fig. 5b). The selectivity of RP to acetate was 0.3 at 8 h (Fig. 5b). The selectivity of NH+4 -N to caproate at 2 h, 4 h, and 8 h was 

7

<!-- page 8 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al.                                                                                                                                                                                                                                     Bioresource Technology_ 



<!-- Start of picture text -->
(a) s0 (b) 3<br>ZZ phosphorus ' tice<br>40 capramm o atenia N 3.0 -~ o ~- aA m tiAc*car<br>< SSlacetate N 25 Pie<br>[| — PhAC<br>= N N N 2”<br>—=f S]N NN NN =Py<br>2 NN N N Ey<br>32 & § WY IN AN 3h<br>210 N BNMNBNBN o><br>= _|N AN BN BN BN 05 6<br>laNN IZAN BASMANNwGASRAN INZ N HASZanN 0.0 aa—<br>2 4 6 8 10 12 2 4 6 8 0 122<br>Time (h) Time (h)<br><!-- End of picture text -->

**Fig. 5.** Performance of the flow-electrode capacitive deionization system in separation of nutrients, acetate and caproate from fermentation broth filtrate: (a) removal efficiency of the ions, and (b) selectivity of the ions. 

3.0, 2.6, and 1.7, respectively (Fig. 5b). The selectivity of NH+4 -N to acetate decrseased from 1.0 at 2 h to 0.8 at 6 h (Fig. 5b). The coexistence of acetate and caproate could undermine the selectivity of RP, which might be related with the predominance of C2H3O– 2 and C6H11O- 2 as anions in the filtrate of fermentation broth (Jiang et al., 2022). Besides, RP in the filtrate of fermentation broth consisted of 98.6 % of HPO2- 4 and 1.4 % of H2PO4- , and the selective transport of H2PO- 4 over HPO42- species was slightly larger at a pH of 9.0 (Bian et al., 2020). The selectivity of HPO42- was lower than that of other monovalent anions in the filtrate of fermentation broth, because the fixed ion-exchange groups of the AEM could hinder the HPO42transport through the membrane (Martí-Calatayud et al., 2025). Overall, the results of this study indicated that the FCDI system exhibited selective separation performance of ions in treating filtrate of fermentation broth with complex ionic components. 

## **4. Conclusions** 

The findings demonstrated that elevated caproate concentration enhanced migration and diffusion flux of caproate, being verified using the computational fluid dynamics simulation. Besides, NH+4 and H2PO−4 prevailed at pH 5.0, substantially facilitating ion separation. Furthermore, acetate outperformed caproate in removal efficiency and flux within the system. Continuous operation demonstrated decreasing removal efficiencies for ions attributed to incomplete ion desorption affecting activated carbon regeneration. The system could effectively promote the selective separation of nutrients and caproate in the filtrate of fermentation broth. Future research should explore alternative flow electrodes, emphasizing robust and good regeneration capability to enhance the performance of systems. 

## **CRediT authorship contribution statement** 

**Huimin Sun:** Writing – original draft, Methodology, Investigation, Data curation. **Pengyao Wang:** Visualization, Validation, Supervision, Software, Formal analysis. **Xuedong Zhang:** Writing – review & editing, Resources, Project administration, Funding acquisition, Conceptualization. **Bo Wu:** Visualization, Validation, Supervision, Software, Formal analysis. **Minhua Cui:** Visualization, Validation, Supervision, Software, Formal analysis. **Hongbo Liu:** Writing – review & editing, Resources, Project administration, Funding acquisition, Conceptualization. **Mustafa Evren Ersahin:** Visualization, Validation, Supervision, Software, Formal analysis. **Hale Ozgun:** Visualization, Validation, Supervision, Software, Formal analysis. **He Liu:** Writing – review & editing, Resources, Project administration, Funding acquisition, Conceptualization. 

## **Declaration of competing interest** 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

## **Acknowledgements** 

This work was supported by the Jiangsu Collaborative Innovation Center of Technology and Material of Water Treatment, Suzhou University of Science and Technology, 215009 (NO. XTCXSZ2022-15), the Taihu Talent Program – Innovative Individual (2022), and the “Shuang Chuang Doctoral Talent” of Jiangsu Province (2022) (NO. JSSCBS20221049). 

## **Appendix A. Supplementary data** 

Supplementary data to this article can be found online at https://doi. org/10.1016/j.biortech.2025.132048. 

## **Data availability** 

Data will be made available on request. 

## **References** 

- Bian, Y., Chen, X., Ren, Z.J., 2020. pH Dependence of Phosphorus Speciation and Transport in Flow-Electrode Capacitive Deionization. Environ. Sci. Technol. 54 (14), 9116–9123. https://doi.org/10.1021/acs.est.0c01836. 

- Chen, C., Tse, Y.L., Lindberg, G.E., et al., 2016. Hydroxide Solvation and Transport. in Anion Exchange Membranes. J. Am. Chem. Soc. 138 (3), 991–1000. https://doi.org/ 10.1021/jacs.5b11951. 

- Chehayeb, K.M., Farhat, D.M., Nayar, K.G., et al., 2017. Optimal design and operation of electrodialysis for brackish-water desalination and for high-salinity brine concentration. Desalination 420, 167–182. https://doi.org/10.1016/j. desal.2017.07.003. 

Chen, T., Xu, L., Wei, S., et al., 2022. Ammonia-rich solution production from coal gasification gray water using Chemical-free Flow-Electrode capacitive deionizationcoupled with a monovalent cation exchange membrane. Chem. Eng. J. 433, 133780. https://doi.org/10.1016/j.cej.2021.133780. 

Cheng, Q., Wang, H., Liu, L., 2022. An ion mass transfer model of electrodialysis regenerator for inorganic salt liquid desiccants. Energy 239, 122432. https://doi. org/10.1016/j.energy.2021.122432. 

Domingos, J.M.B., Puccio, S., Martinez, G.A., et al., 2018. Cheese whey integrated valorisation: Production, concentration and exploitation of carboxylic acids for the production of polyhydroxyalkanoates by a fed-batch culture. Chem. Eng. J. 336, 47–53. https://doi.org/10.1016/j.cej.2017.11.024. 

Dahiya, S., Mishra, B.K., 2020. Enhancing understandability and performance of flow electrode capacitive deionisation by optimizing configurational and operational parameters: A review on recent progress. Sep. Purif. Technol. 240, 116660. https:// doi.org/10.1016/j.seppur.2020.116660. 

8

<!-- page 9 -->
_Bioresource Technology 419 (2025) 132048_ 

_H. Sun et al._ 

- Cokgor, E.U., Oktay, S., Tas, D.O., et al., 2009. Influence of pH and temperature on soluble substrate generation with primary sludge fermentation. Bioresour. Technol. 100, 380–386. https://doi.org/10.1016/j.biortech.2008.05.025. 

- Fang, K., Gong, H., He, W., et al., 2018. Recovering ammonia from municipal wastewater by flow-electrode capacitive deionization. Chem. Eng. J. 348, 301–309. https://doi. org/10.1016/j.cej.2018.04.128. 

- Jiang, H., Zhang, J., Luo, K., et al., 2022. Effective fluoride removal from brackish groundwaters by flow-electrode capacitive deionization (FCDI) under a continuousflow mode. Sci Total Environ. 804, 150166. https://doi.org/10.1016/j. scitotenv.2021.150166. 

- Karanasiou, A., Angistali, K., Plakas, K.V., et al., 2023. Ammonia recovery from anaerobic-dewatered sidestream digestate with vacuum membrane distillation. Sep. Purif. Technol. 314, 123602. https://doi.org/10.1016/j.seppur.2023.123602. 

- Kim, J.-H., Lee, M., Jeong, H., et al., 2023. Recycling of minerals with acetate separation in biological syngas fermentation with an electrodialysis system. Chem. Eng. J. 459, 141555. https://doi.org/10.1016/j.cej.2023.141555. 

- Liu, H., Han, P., Liu, H., et al., 2018. Full-scale production of VFAs from sewage sludge by anaerobic alkaline fermentation to improve biological nutrients removal in domestic wastewater. Bioresour. Technol. 260, 105–114. https://doi.org/10.1016/j. biortech.2018.03.105. 

- Lin, L., Hu, J., Liu, J., et al., 2020. Selective Ammonium Removal from Synthetic Wastewater by Flow-Electrode Capacitive Deionization Using a Novel K(2)Ti(2)O(5)Activated Carbon Mixture Electrode. Environ. Sci. Technol. 54 (19), 12723–12731. https://doi.org/10.1021/acs.est.0c04383. 

- Li, W., Changyong, Z., Calvin, H., et al., 2020. Equivalent film-electrode model for flowelectrode capacitive deionization: Experimental validation and performance analysis. Water Res. 181, 115917. https://doi.org/10.1016/j.watres.2020.115917. 

- Li, R., Fan, X., Jiang, Y., et al., 2023a. From anaerobic digestion to single cell protein synthesis: A promising route beyond biogas utilization. Water Res. 243, 120417. https://doi.org/10.1016/j.watres.2023.120417. 

- Li, Y., Liu, Y., Wang, H., et al., 2023b. In situ remediation mechanism of internal nitrogen and phosphorus regeneration and release in shallow eutrophic lakes by combining multiple remediation techniques. Water Res. 229, 119394. https://doi.org/10.1016/ j.watres.2022.119394. 

- Li, X., Lei, X., Guo, Z., et al., 2024. Enhancing chain-elongating microbiomes: Sequential fungi-bacteria cooperation for efficient food waste upgrading using endogenous electron donors. Chem. Eng. J. 488, 150849. https://doi.org/10.1016/j. cej.2024.150849. 

- Martin-Espejo, J.L., Gandara-Loe, J., Odriozola, J.A., et al., 2022. Sustainable routes. for acetic acid production: Traditional processes vs a low-carbon, biogas-based strategy. Sci. Total Environ. 840, 156663. https://doi.org/10.1016/j.scitotenv.2022.156663. 

- Martí-Calatayud, M.C., Ruiz-García, M., P´erez-Herranz, V., 2025. On the selective transport of mixtures of organic and inorganic anions through anion-exchange membranes: A case study about the separation of nitrates and citric acid by electrodialysis. Sep. Purif. Technol. 354, 128951. https://doi.org/10.1016/j. seppur.2024.128951. 

- Shin, Y.-U., Lim, J., Boo, C., et al., 2021. Improving the feasibility and applicability of flow-electrode capacitive deionization (FCDI): Review of process optimization and energy efficiency. Desalination 502, 114930. https://doi.org/10.1016/j. desal.2021.114930. 

- Sun, H., Zhang, X., Cui, M., et al., 2023a. Separation of nutrients and acetate from sewage sludge dewatered sidestream in flow-electrode capacitive deionization system: Competitive mechanisms of ions and influence of activated carbon. Bioresour. Technol. 390, 129864. https://doi.org/10.1016/j.biortech.2023.129864. 

- Sun, H., Zhang, X., Zheng, Z., et al., 2023b. Effective mitigation of ammonia in sewagesludge-derived dewatered sidestream using flow-electrode capacitive deionization. J. Environ. Manage. 325 (Pt A), 116630. https://doi.org/10.1016/j. jenvman.2022.116630. 

- Song, X., Kong, F., Liu, B.-F., et al., 2024. Combined transcriptomic and metabolomic analyses of temperature response of microalgae using waste activated sludge extracts for promising biodiesel production. Water Res. 251, 121120. https://doi.org/ 10.1016/j.watres.2024.121120. 

- Song, J., Zhao, X., Liu, R., et al., 2025. Simultaneous removal and recovery of ammonium and phosphate ions using flow electrode capacitive deionization through the struvite generation mechanism. Sep. Purif. Technol. 358, 130395. https://doi.org/10.1016/ j.seppur.2024.130395. 

- Tang, J., Yang, H., Pu, Y., et al., 2023. Caproic acid production from food waste using indigenous microbiota: Performance and mechanisms. Bioresour. Technol. 387, 129687. https://doi.org/10.1016/j.biortech.2023.129687. 

- Wang, B.Y., Zhang, N., Li, Z.Y., et al., 2019. Selective Separation of Acetic and Hexanoic Acids across Polymer Inclusion Membrane with Ionic Liquids as Carrier. Int. J. Mol. Sci. 20 (16), 3915. https://doi.org/10.3390/ijms20163915. 

- Wu, J., Ding, W., Shen, N., et al., 2023. Selective separation of volatile fatty acids and phosphorous recovery from fermented broth using flow-electrode capacitive deionization. Waste Manage. 165, 12–18. https://doi.org/10.1016/j. wasman.2023.04.021. 

- Yu, C., Xu, L., Mao, Y., et al., 2021. Efficient recovery of carboxylates from the effluents treated by advanced oxidation processes using flow-electrode capacitive deionization in short-circuited closed-cycle operation. Sep. Purif. Technol. 275, 119151. https://doi.org/10.1016/j.seppur.2021.119151. 

- Yang, L., Chen, L., Zhao, C., et al., 2023. Biogasslurry recirculation regulates food waste fermentation: Effects and mechanisms. J. Environ. Manage. 347, 119101. https:// doi.org/10.1016/j.jenvman.2023.119101. 

- Zourmand, Z., Faridirad, F., Kasiri, N., et al., 2015. Mass transfer modeling of desalination through an electrodialysis cell. Desalination 359, 41–51. https://doi. org/10.1016/j.desal.2014.12.008. 

- Zhang, Y., Liu, R., Lang, Q., et al., 2018. Composite anion exchange membrane made by layer-by-layer method for selective ion separation and water migration control. Sep. Purif. Technol. 192, 278–286. https://doi.org/10.1016/j.seppur.2017.10.022. 

- Zhao, Y., Li, Y., Yuan, S., et al., 2019. A chemically assembled anion exchange membrane surface for monovalent anion selectivity and fouling reduction. J. Mater. Chem. A 7 (11), 6348–6356. https://doi.org/10.1039/c8ta11868j. 

- Zhu, H., Yang, B., Gao, C., et al., 2020. Ion transfer modeling based on Nernst–Planck theory for saline water desalination during electrodialysis process. Asia-Pac. J. Chem. Eng. 15 (2), 2410. https://doi.org/10.1002/apj.2410. 

- Zhang, J., Tang, L., Tang, W., et al., 2020. Removal and recovery of phosphorus from low-strength wastewaters by flow-electrode capacitive deionization. Sep. Purif. Technol. 237, 116322. https://doi.org/10.1016/j.seppur.2019.116322. 

- Zhang, W., Xue, W., Xiao, K., et al., 2023. Selection and optimization of carbon-based electrode materials for flow-electrode capacitive deionization. Sep. Purif. Technol. 315, 123649. https://doi.org/10.1016/j.seppur.2023.123649. 

- Zhu, X.-Z., Wang, L.-F., Pan, X.-R., et al., 2023. Selective separation of volatile fatty acids, nitrogen and phosphorus from anaerobic acidogenic fermentation via forward osmosis membrane process. Chem. Eng. J. 453, 139871. https://doi.org/10.1016/j. cej.2022.139871. 

- Zhao, J., Ma, H., Gao, M., et al., 2024. Advancements in medium chain fatty acids production through chain elongation: Key mechanisms and innovative solutions for overcoming rate-limiting steps. Bioresour. Technol. 408, 131133. https://doi.org/ 10.1016/j.biortech.2024.131133. 

9
