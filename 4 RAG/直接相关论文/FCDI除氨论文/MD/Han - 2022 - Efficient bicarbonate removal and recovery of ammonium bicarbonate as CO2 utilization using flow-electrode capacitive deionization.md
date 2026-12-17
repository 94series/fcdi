<!-- page 1 -->
Chemical Engineering Journal 431 (2022) 134233 

~~On~~ Contents lists available at ScienceDirect 

# Chemical Engineering Journal 

journal homepage: www.elsevier.com/locate/cej 



<!-- Start of picture text -->
‘Chemical<br>Reia<br><!-- End of picture text -->

## Efficient bicarbonate removal and recovery of ammonium bicarbonate as CO2 utilization using flow-electrode capacitive deionization 



<!-- Start of picture text -->
®<br><!-- End of picture text -->

### Sanghwi Han<sup>a</sup> , Sung-il Jeon<sup>a</sup> , Jiho Lee<sup>b</sup> , Jaewuk Ahn<sup>a</sup> , Changha Lee<sup>a</sup> , Jaehan Lee<sup>c,*</sup> , Jeyong Yoon<sup>a,d,*</sup> 

a _School of Chemical and Biological Engineering, College of Engineering, Institute of Chemical Processes, Seoul National University (SNU), 1 Gwanak-ro, Gwanak-gu, Seoul 08826, Republic of Korea_ 

b _Water Cycle Research Center, Korea Institute of Science and Technology, Seoul 02792, Republic of Korea_ 

c _Department of Biological and Chemical Engineering, College of Science and Technology, Hongik University, 2639 Sejong-ro, Sejong-si 30016, Republic of Korea_ d _Korea Environment Institute, 370 Sicheong-daero, Sejong-si 30147, Republic of Korea_ 

A R T I C L E I N F O A B S T R A C T _Keywords:_ The use of wastewater for CO2 mineralization is a promising strategy that not only addresses environmental Flow-electrode capacitive deionization issues (i.e., preventing greenhouse gas emissions and algal blooms by CO2 removal), but also produces economic COSwine wastewater 2 utilization benefits (i.e., recovery of carbonate-based minerals). In this study, we propose an innovative flow-electrode Ammonium bicarbonate capacitive deionization (FCDI) system for efficient bicarbonate ion (HCO3− ) removal and ammonium bicarEnrichment nium ions (NHbonate (NH4HCO4+3) and HCO) enrichment from synthetic swine wastewater, which commonly contains excessive ammo-3− . The effects of different operational parameters for HCO3− removal and enrichment were investigated. At optimal operating conditions, we achieved approximately 1.61 M of NH4HCO3 concentrated solution with 97.2% of purity in 30 h with a C removal rate of 1.01 kg C m<sup>−2</sup> d<sup>−1</sup> and energy consumption of 2.87 kWh kg<sup>−1</sup> C. This is a removal rate of approximately 2–5 times greater than other electrochemical systems and 25% less energy consumption. In addition, the feasibility of the NH4HCO3 enrichment via the FCDI system was also verified by X-ray diffraction (XRD) analysis and Raman spectroscopy. This work provides an efficient strategy for NH4HCO3 enrichment from swine wastewater and a great potential to expand the scope of CO2 utilization. 

#### **1. Introduction** 

Since the industrial revolution, atmospheric carbon dioxide (CO2) concentrations have concomitantly risen rapidly. The global atmospheric CO2 reached up to 416 ppm in June 2021, which is a level approximately 1.5 times higher than in 1780 [1]. CO2, which is known as the main culprit of the greenhouse effect, not only increases the average global temperature but also causes ocean acidification [2] and algal growth [3,4]. The atmospheric CO2 reaches equilibrium with the total dissolved inorganic carbon (DIC) in natural waters, which mostly exists as bicarbonate ions (HCO3− ) at pH 7–9 [5]. Therefore, effectively removing HCO3− from natural water can be an efficient strategy for controlling the atmospheric CO2 level without confronting the need to directly treat large volumes of air. 

The livestock industry is a major source of bicarbonate-rich wastewater, which has been well known to produce considerable amounts of greenhouse gases from animal-based food production (up to 13.39 kgCO2/kgproduct) [6]. Swine wastewater, which generally contains high concentrations of ammonium ions (NH4+) and HCO3− [3,7], has caused serious environmental problems, including greenhouse gas emissions [8–10]. High concentrations of ammonia cause severe eutrophication, soil acidification, as well as critical toxicants to aquatic organisms [11]. In particular, approximately 6.0 billion tons of swine wastewater are discharged annually in China without proper disposal [12] and thousands of farms have been forced to close since 2013 due to the launch of the “Environmental Protection Storm” by the Chinese government [7]. Considering the increased meat consumption due to rapid global population growth, swine wastewater treatment is essential to alleviate 

* Corresponding author at: Department of Biological and Chemical Engineering, College of Science and Technology, Hongik University, 2639 Sejong-ro, Sejong-si 30016, Republic of Korea (Jaehan Lee). School of Chemical and Biological Engineering, College of Engineering, Institute of Chemical Processes, Seoul National University (SNU), 1 Gwanak-ro, Gwanak-gu, Seoul 08826, Republic of Korea (Jeyong Yoon). 

_E-mail addresses:_ ljh0322@hongik.ac.kr (J. Lee), jeyong@snu.ac.kr (J. Yoon). 

https://doi.org/10.1016/j.cej.2021.134233 Received 21 October 2021; Received in revised form 3 December 2021; Accepted 15 December 2021 Available online 18 December 2021 1385-8947/© 2021 Elsevier B.V. All rights reserved.

<!-- page 2 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 

global warming and environmental pollution. 

Although swine manure causes serious damage to the environment, it can be an excellent recoverable resource with large amounts of ammonia, a valuable nutrient. Since ammonia is one of the most valuable chemicals for industrial, agriculture, and carbon-free energy carriers, ammonia recovery has drawn increasing attention in recent years [11,13–15]. Especially, the swine wastewater contains abundant nutrients suitable for producing resources like ammonium bicarbonate (NH4HCO3), which is widely used in the plastics and rubber industry [16], agriculture [17], and the manufacture of ceramics [18]. In other words, swine wastewater has great conditions for CO2 utilization technology. In addition, it is a considerable strategy for reducing CO2 and recovering ammonia by capturing NH4+ and HCO3− from swine wastewater. Recently, electrodialysis (ED) has been proposed as a promising nutrient recovery technology for the removal and enrichment of NH4HCO3 due to its environmentally benign operation and technical feasibility [19–21]. However, high energy consumption and low removal rate are considered major drawbacks for the industrialization of the ED system. Thus, the development of a more energy-efficient and fast electro-concentration technique is essential for the removal and recovery of carbonate-based minerals. 

Herein, we inceptively demonstrate a sustainable flow-electrode capacitive deionization (FCDI) system for energy-efficient removal and enrichment of NH4HCO3 as CO2 utilization from synthetic swine wastewater. Although FCDI is initially proposed as a desalination system, various studies have expanded its application to nutrient concentration and recovery from pollutants [11,22–24]. This technology has outstanding ion removal performance with the possibility of continuous operation [25–27] and a compact modular configuration that is advantageous for scale-up [28]. It is also estimated to have a high potential to effectively capture dissolved CO2 gas [29]. In this study, we first examined the HCO3– removal and enrichment performance at various operational parameters including operating voltages, feed solution flow rates, and feed solution pH. Based on the optimization of the aforementioned operating conditions, a long-term enrichment experiment was conducted to confirm the performance of the FCDI system for NH4HCO3 enrichment from synthetic swine wastewater. Finally, the feasibility of the NH4HCO3 enrichment via the FCDI system was verified by evaluating the produced sample with X-ray diffraction (XRD) analysis and Raman spectroscopy. 

#### **2. Materials and methods** 

#### _2.1. Reagents_ 

All chemicals were reagent grade and used without further purification and were purchased from Sigma-Aldrich Co. All solutions were prepared with deionized water (18.2 MΩ∙cm, Milli-Q® Direct 8 system, Merck Millipore, MA, USA). A simple synthetic wastewater was prepared by dissolving 80 mM of NH4HCO3 in deionized water. To investigate the realistic performance of the FCDI system in swine wastewater, a solution containing Ca<sup>2+</sup> , and PO4-P was also prepared (see compositions in Table S1) and tested. The synthetic swine wastewater was made referring to previous studies [3,7]. 

Flow-electrode slurry containing 15 wt% carbon was prepared by mixing 14 wt% porous activated carbon (AC) powder (MSP-20X, Kansai Coke & Chemicals Co, Japan), 1 wt% carbon black (CB) powder (Super P, Imerys Graphite & Carbon, Switzerland), and 85 wt% deionized water (50 mL). NH4HCO3 (0.2 M) was dissolved in the flow-electrode slurry because the FCDI system showed high performance with a small amount dissolved ( **Fig. S1** ). The flow-electrodes were stirred for 3 h for complete dispersion before the FCDI experiment. 

#### _2.2. Experimental setup_ 

A schematic of the FCDI system is shown in Fig. 1. The FCDI cell is a 



<!-- Start of picture text -->
Fresh water<br>[ | it<br>| COE co<br>electrode om<br>a) BD O}© OH Onn ion<br>= (e @ HCO, ion<br>ectrodeFl — £ + @ @ carbon<br>pump Feed water<br>Oy,<br><!-- End of picture text -->

**Fig. 1.** Schematic of the flow-electrode capacitive deionization (FCDI) process for bicarbonate removal and enrichment. 

three-chambered unit that was configured of a set of graphite current collectors with carved flow channels (2 mm width and 2 mm depth) and a pair of ion exchange membranes (CMV and AMV, Selemion, Japan). The effective contact area (Aeff) between the ion exchange membranes and the flow-electrode slurry was approximately 14.1 cm<sup>2</sup> . To separate monovalent ions from synthetic wastewater, monovalent-selective membranes (CIMS and ACS, Astom, Japan) were used only for feed solution pH control experiments. The feed water channel consisted of three sheets of nylon mesh (40 mm × 70 mm, thicknesses of ~ 0.1 and 0.4 mm) as a spacer, which were sealed with a silicon rubber gasket (0.55 mm thick). The FCDI cell was held using a polyvinyl chloride endplate. 

Flow-electrode slurry was continuously recirculated as shortcircuited closed-cycle (SCC) mode at a constant volume flow of 25 mL min<sup>−1</sup> using peristaltic pumps (Masterflex L/S 7524–55, Cole-Parmer Instrument Co, USA). So, the ions absorbed in the electric double layers (EDLs) were released by the neutralization of the oppositely charged carbon electrode particles to regenerate the electrode [25]. The FCDI system was operated at constant voltage mode using a battery cycler (WBS3000M2, WonA Tech, Republic of Korea). The effect of operational parameters such as applied voltage (0.3–1.8 V) and feed solution flow rate (1–5 mL min<sup>−1</sup> ) were investigated for FCDI system optimization. Except for the optimization experiments, all experiments were conducted at a cell voltage of 1.2 V and 2 mL min<sup>−1</sup> of feed solution flow rate. The electrical conductivity of effluent was continuously measured with a conductivity meter (3574-10C, Horiba, Japan) and the pH value of the flow-electrode reservoir was monitored by a pH meter (9618S, Horiba, Japan). 

#### _2.3. Sample analysis_ 

The concentrated solution was separated from the flow-electrode reservoir through centrifugation (4,000 rpm for 10 min) followed by filtration (0.45 μm) to remove the carbon particles. The ion concentrations of NH4+ and Ca2+ were measured using ion chromatography (ICS1100, Thermo Fisher Scientific Inc, USA) with a CS12A column, and HCO3 − and PO4-P were measured by ion chromatography (DX-120, Thermo Fisher Scientific Inc, USA) with an AS16 column. To measure the total amount of NH4+, HCO3− and HPO42− in the solution, their pH values were controlled to approximately 5, 8, and 9, respectively, before ion chromatography analysis. To obtain a solid NH4HCO3 sample, the filtrated solution was set in a freezer for 24 h to be fully frozen and was freeze-dried (− 45<sup>◦</sup> C, 10 Pa, 10 h) using a freeze-dryer (FDU-1200, Eyela, Republic of Korea). The surface of the sample was characterized by field-emission scanning electron microscopy (FE-SEM, Auriga, Carl Zeiss, Germany). The crystal structure and elemental composition were analyzed by X-ray diffraction (XRD, D/Max 2500 V, Rigaku, Japan) with Cu Kα radiation (40 kV, 30 mA) in the 2θ range of 10<sup>◦</sup> –60<sup>◦</sup> at a scan rate 

2

<!-- page 3 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 

of 2<sup>◦</sup> /s. Raman spectroscopy measurements were conducted with a confocal Raman microscope (LabRam 300, JY-Horiba, Japan) equipped with a thermoelectrically cooled charge-coupled device (CCD) detector. The 660 nm laser line from a diode-pumped solid-state laser (Cobolt Flamenco, Sweden) was used for excitation sources. 

#### _2.4. Calculations and analytical methods_ 

The bicarbonate removal efficiency ( _ηc_ , %), current efficiency ( _CE_ , %), C flux ( _Fc_ , kg C m<sup>−2</sup> d<sup>−1</sup> ), total energy consumption ( _Ec,_ kWh kg<sup>−1</sup> C) and purity (%) were calculated as Eqs. (1) to (5) [23]. 



where _CC,inf_ and _CC,eff_ are the influent and effluent concentrations, respectively. 



where _F_ is Faraday constant (96,485C/mol), _V_ is the volume of the feed solution, and _I_ is the current (A) applied. 





where _q_ is the flow rate of the feed stream, _A_ is the effective area between the ion-exchange membrane and the flow-electrode, and _E_ is the applied voltage (V). 



where _CC_ is bicarbonate concentration and _Ctotal_ is the total anion con- 

centration of the flow-electrode reservoir. 

#### **3. Results and discussion** 

#### _3.1. Investigation of FCDI system performance at various operating conditions_ 

#### _3.1.1. Effects of operating voltage and feed solution flow rate_ 

In order to evaluate FCDI performance for HCO3– removal at various operating conditions, the system was tested at different voltages (0.6 to 1.8 V) and flow rates (1 to 5 mL min<sup>−1</sup> ) with simple synthetic swine wastewater. All experiments were conducted for 5 min because the conductivity of effluent was stabilized when this system was operated for more than 5 min. The effect of operating voltage and feed solution flow rate on the FCDI desalination performance, current density, energy consumption, and current efficiency are presented in Fig. 2. As can be seen in Fig. 2 **a** , HCO3– removal performance is directly and inversely correlated with the operating cell voltage and feed stream rate, respectively. Note that HCO3– removal performance can be inferred by variations in conductivity since NH4HCO3 concentration has a linear relationship with the conductivity ( **Fig. S2** ). The FCDI system exhibited 



<!-- Start of picture text -->
E) b<br>Us lo.a  eerONL gg Simin" E 1 42 0 0 iGhe Tonk;i<br>SoO3 04 ss ss So 52 @---.g_3mb min"<n5a 100 ageoehee- & Tet mine}<br>a an 2 mL min‘ & 80 » Gaeae ------m<br>02 ae Pe eee<br>4 mb min g 6 el<br>0.0 40<br>0.6 0.9 1.2 1.5 18 0.6 0.9 1.2 1.5 18<br>(c) Voltage (V) Voltage (V)<br>1.0<br>5 (d)<br>oa<br>£4=~ s>08g°<br>§ 206<br>33 ES<br>£04<br>= 6<br>5 £<br>a2 5<br>6 002<br>° > > >>>!<br>uw 1 0.0 SEsee<br>06 09 1.2 15° 18 1 2 3 5<br>Voltage (V) Flow rate (mL min”)<br><!-- End of picture text -->

**Fig. 2.** Variations in the (a) effluent conductivity, (b) current density, (c) energy consumption, and (d) current efficiency as a function of operating voltage and feed stream rate. 

3

<!-- page 4 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 

high removal efficiency of 43–78% at a flow rate of 1 mL min<sup>−1</sup> in voltage ranges from 0.6 to 1.8 V. Approximately 10–31% of removal efficiency was achieved at 5 mL min<sup>−1</sup> . However, the current density only increased approximately 1.8 times (46 to 81A m<sup>−2</sup> ) with applied voltage change (0.6 to 1.8 V) at 1 mL min<sup>−1</sup> whereas up to 2.9 times improvement in current density was observed at 5 mL min<sup>−1</sup> (Fig. 2 **b** ). It has been reported by previous studies that IEMs form localized ion concentrations in excess of the bulk solution via their affinity for counterions [30,31]. This localized effect induces back-diffusion and interrupts further ion transport, which prevents effective charge transport and demands a high operating voltage [32]. In addition, because this phenomenon affects the FCDI system more at lower voltages and lower flow rates, which is congruent to earlier reports [23,30], the current density augmentation was the lowest at 1 mL min<sup>−1</sup> . 

> – removal The energy consumption and current efficiency for HCO3 were also evaluated. As shown in Fig. 2 **c** , the energy consumption per gram of removed carbon evidently increased with increased operating voltage for all flow rates. In particular, the energy consumption was the highest at a flow rate of 1 mL min<sup>−1</sup> at voltage ranges of 0.9 to 1.8 V while there was no significant difference among flow rates of 2–5 mL min<sup>−1</sup> . This relatively high energy consumption might be influenced by the aforementioned ion localizing effect of IEM. Consequently, the flow rate of 2 mL min<sup>−1</sup> was selected as the optimal flow rate due to its relatively high HCO3– removal efficiency and low energy consumption. Fig. 2 **d** shows variations of the current efficiency to the cell voltage. Although the current efficiencies showed a notable increase when the cell voltage changed from 0.6 to 1.2 V, the increase was reduced at voltage ranges of 1.2 to 1.8 V regardless of the flow rate. This trend might be attributed to the back-diffusion against the electrical field (note that NH4HCO3 concentration of flow-electrode reservoir is 200 mM while feed solution is 80 mM) [33,34]. The ion flux caused by backdiffusion was relatively constant while the ion flux induced by applied voltage increased with the voltage. Therefore, at higher voltages (above 1.2 V), the concentration diffusion became less significant, which led to higher current efficiency. Thus, considering the energy consumption and current efficiency, a cell voltage of 1.2 V was used for subsequent experiments. 

#### _3.1.2. Effects of feed solution pH_ 

NH4+ and HCO3– molar fractions are controlled by pH. In addition, swine wastewater has a wide range of pH from 7.1 to 9.1 [3,7,35]. Therefore, the pH of the feed solution is an important parameter that influences the FCDI system performance. As the relative composition of NH4+ and HCO3– are different depending on the pH ( **Fig. S3** ), the experiments were conducted using feed solutions with three different pH values (7.3, 7.9, and 8.5) to find optimal pH that sustains a high 

concentration of NH4+ and HCO3– after considering the dissociation equilibrium of NH4+ and HCO3– at pH values (see details in Supporting Information and **Fig. S5** ). 

Fig. 3 **a** shows that the removed NH4HCO3 amount and current efficiency were the highest for pH 7.9 (2.6 mmol of NH4HCO3 per 1 h) among three different pH-controlled systems. The removed NH4HCO3 amount could be calculated from the conductivity profiles displayed in Fig. 3 **b** , because the conductivity increased linearly with NH4HCO3 concentration in all three solution conditions ( **Fig. S5** ). This agrees with the calculated NH4+ and HCO3– fractions (Table S2). Both NH4+ and HCO3– fractions were above 95% at pH 7.9, while HCO3– and NH4+ fractions of pH 7.3 and 8.5 were less than 90%, respectively. In essence, more than 10% of HCO3– or NH4+ ions became dissolved H2CO3(aq) or NH3(aq), which were neutral and could not be migrated towards the formulated electric double layers. Therefore, the pH value of 7.9 was selected as an optimal condition of the feed solution, which implied the importance of controlling the pH value of swine wastewater before using the FCDI system. 

#### _3.2. Enrichment of NH4HCO3 from synthetic swine wastewater_ 

_3.2.1. Analysis of the FCDI system performance during long-term operation_ Based on the results in the previous sections, a long-term concentration experiment was performed to verify the feasibility of the FCDI system for NH4HCO3 enrichment via synthetic swine wastewater under optimal operating conditions (i.e., cell voltage = 1.2 V, feed flow rate = 2 mL min<sup>−1</sup> , a closed system, feed solution pH = 7.9, and flow-electrode volume = 50 mL). The properties of the synthetic swine wastewater are listed in Table S2. As shown in Fig. 4 **a** , the removed NH4HCO3 concentration and the pH of flow-electrode increased to approximately 1.9 M and 9.0 after 30 h, respectively. NH4HCO3 is chemically unstable and easily decomposes to form NH3 and CO2, which causes loss of HCO3– and an incremental increase in the pH of the solution [36,37]. Accordingly, the molarity (M, mol/L) was used to directly compare the removed and the concentrated amount, which will be discussed in the subsequent section. The degree of removal gradually decreased with time, due to a decrease in desalination performance and operating current (Fig. 4 **b** ). This gradual decrease was caused by a decrease in activated carbon (AC) content via water transfer from the feed solution to the flow-electrode due to hydrated ions and osmosis [38]. As shown in **Fig. S1** , the desalination performance increases when the NH4HCO3 concentration in the flow-electrode reservoir increases from 0.2 to 0.5 M, but decreases gradually thereafter. This is because, at a low concentration, the conductivity of the flow-electrode increases as the NH4HCO3 concentration increases, which supports desalting performance, but when the concentration is too high, the performance decreases owing to water 



<!-- Start of picture text -->
— 30-4) (b)<br>rj€ 0.80 1.0 ft-e -maypH7.9<br>— ry A- pH 8.5<br>° 27 75 &<br>g 0.75 & .o94 |<br>afa eooS |<br>x 0.70 3<br>2 24 = P08<br>eo] o<br>$ 0.65 83 07 sececcececococeccococees,Orad<br>E24<br>C3 0.60 06<br>7.3 7.9 8.5 0 10 20 30 40 50 60<br>Feed solution pH value Time (min)<br><!-- End of picture text -->

**Fig. 3.** Effect of different feed solution pH values on (a) NH4HCO3 removal performance and current efficiency as well as (b) effluent conductivity profiles during 1 h operation. 

4

<!-- page 5 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 



<!-- Start of picture text -->
= 20-) 9.2 (b) 0.18<br>= m 1.0<br>s5 aaaeenli. °0 0.16;<br>ad ris ss me 7<br>= want’ ” < pAAnnnnhsAAAsndni <<br>8 7 . Onn Fe ’ 7 014 S<br>$ 1.0 a Pa x Q 06 ‘a ro<br>8 “ aa 34 * 38 “ann axnneesean” £<br>8.2 °<br>Hy 0544 a = © 04 LiPo uto12 5<br>aelas”oo 0078 8.078 Me0.0 0.100.08<br>0 5 10 15 20 25 30 0 5 10 15 20 2 30<br>Time (h) Time (h)<br><!-- End of picture text -->

**Fig. 4.** Time-course results of the (a) removed NH4HCO3 concentration and pH of the flow-electrode reservoir as well as (b) effluent conductivity and current. 

migration by osmotic pressure. Therefore, we weighed the initial and final flow-electrode reservoir to measure the amount of additional water, which found that approximately 25.6 mL of water was transferred after 30 h. The aforementioned 1.9 M of concentration was calculated considering this added water. The bicarbonate removal efficiency ( _ηc_ ), C flux ( _Fc_ ), and total energy consumption ( _Ec_ ) were also calculated according to Eqs. (1) to (4). As illustrated in Table S3, our system showed 1.01 kg C m<sup>−2</sup> d<sup>−1</sup> of _Fc_ , and 2.87 kWh kg<sup>−1</sup> C for _Ec_ , which are approximately 2–5 times higher and 4 times lower, respectively, than those of other electrochemical systems. These results demonstrated the superb capability of the FCDI system for the removal and recovery of NH4HCO3. 

#### _3.2.2. Sample analysis_ 

In order to analyze the chemical composition of the flow-electrode reservoir, the concentrated electrolyte was effectively separated from the slurry electrode by centrifugation and filtration. The concentrated samples were obtained every 10 h and the results are shown in Fig. 5. The FCDI system successfully concentrated HCO3– up to 1.61 M for 30 h with a purity of 97.2% from synthetic swine wastewater (Ca<sup>2+</sup> and PO4P concentrations were 0.03 and 0.05 M after 30 h, respectively). It can be seen that the NH4+ concentrations (0.86, 1.33, and 1.65 M for 10, 20, 



<!-- Start of picture text -->
18<br>NH," .<br>S15 EEJmceHo,<br>= |mmro.r<br>c 1.2<br>§<br>s<br>£09<br>o<br>2 0.6<br>6<br>S03<br>0.0<br>10 20 30<br>Time (h)<br><!-- End of picture text -->

**Fig. 5.** Variations of NH4+, HCO3–, Ca2+, and PO4-P concentration in the flowelectrode reservoir with the elapsed time. 

and 30 h, respectively) were steadily higher than those of HCO3– (0.78, 1.29, and 1.61 M for 10, 20, and 30 h, respectively). This is because when NH4HCO3 decomposes to form NH3 and CO2, the dissolved CO2 is more easily transformed to the gas phase than ammonia due to its relatively low solubility. To minimize the losses of NH4+ and HCO3– caused by the gaseous state, the flow-electrode was sealed during longterm operation. Details of ion loss as well as sealed and unsealed flowelectrode system comparisons can be found in the Supporting Information ( **Fig. S6-8** ). The Ca<sup>2+</sup> (0.015, 0.027, and 0.032 M for 10, 20, and 30 h, respectively) concentrations and PO4-P (0.02, 0.031, and 0.037 M for 10, 20, and 30 h, respectively) concentrations were also gradually increased. It can be seen that the ratio of the concentration of HCO3– to that of PO4-P is ca. 40 times and remains constant regardless of the elapsed time. Consequently, the losses of NH4+ and HCO3– after 30 h were nearly 19% and 21%, respectively. The details of the loss were covered in the Supporting Information ( **Fig. S9** ). These losses might be attributed to AC adsorption [11] and transformation to a gas phase. To achieve effective NH4HCO3 enrichment, further investigations should be performed on the modification of membranes to minimize the water transfer and the optimization of concentrating conditions to reduce the NH4HCO3 loss. 

The solid NH4HCO3 compound cannot be obtained by distillation due to its low thermal stability. Accordingly, the solid NH4HCO3 was ~ obtained through supersaturation at low temperatures (− 18 to 4<sup>◦</sup> C) in previous studies [20,21]. However, since this method using supersaturation has a low yield, the sample was obtained via freeze-drying in this study. From this system, we obtained the amount yield efficiency as 21% per ammonium/bicarbonate adsorbed from the feed solution. As can be seen from the image in Fig. 6 **a** , we successfully gained a loosely structured white-colored powder from the FCDI system. The magnified SEM images show crystals of nearly 100 μm in size, which had a porous structure (Fig. 6 **b** ). The formed crystals were identified as pure NH4HCO3 through XRD analysis and Raman spectroscopy. Our sample exposed all characteristic NH4HCO3 peaks [39], indicating the presence of the target product (Fig. 6 **c** ). The Raman spectra also confirmed that the sample displayed identical peaks with pure NH4HCO3 compounds (Fig. 6 **d** ). These results verified the feasibility of the FCDI system for efficient NH4HCO3 enrichment. 

#### **4. Conclusion** 

Bicarbonate and ammonium removal from wastewaters will not only prevent environmental pollution but will also produce worthy compounds such as NH4HCO3. In this study, the FCDI system was employed to concentrate NH4HCO3 from synthetic swine wastewater. The 

5

<!-- page 6 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 



<!-- Start of picture text -->
(a) (b)<br>' ny<br>a at t<br>(c) ‘~NH,HCO,] (d)<br>.<br>33<br>£&<br>r=) 2 eee<br>s § NH,HCO,<br>= 7? =<br>.<br>re<br>10 20 30 40 50 60 0 500 1000 1500 2000 2500 3000 3500<br>20 (degree) Raman shift (cm)<br><!-- End of picture text -->

**Fig. 6.** (a) Photo and (b) SEM images of the produced sample. (c) XRD spectrum of the produced sample with known peaks for the NH4HCO3 marked with diamond symbols [39]. (d) Raman spectra of the sample and the NH4HCO3 reagent from Sigma-Aldrich. 

parametric investigation of the FCDI system was conducted by modifying operational parameters such as applied voltage, feed solution flow rate, and feed solution pH to recommend optimum operating conditions. At optimized operating conditions, we achieved approximately 1.61 M of NH4HCO3 concentrated solution with 97.2% of purity after 30 h with 1.01 kg C m<sup>−2</sup> d<sup>−1</sup> of _Fc_ and 2.87 kWh kg<sup>−1</sup> C for _Ec_ , which is comparable to other electrochemical systems. Furthermore, according to the XRD analysis and Raman spectroscopy measurements, it was verified that the NH4HCO3 was successfully concentrated by the FCDI system. These results demonstrate that FCDI is a promising system for NH4HCO3 enrichment from swine wastewater and can potentially expand the scope of CO2 utilization. To fully understand the mechanisms underlying the FCDI performance with bicarbonate removal and enrichment, there need to be future investigations to reduce the loss in NH4HCO3. 

#### **Declaration of Competing Interest** 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

#### **Acknowledgements** 

This work was supported by the National Research Foundation of Korea (NRF) grant funded by the Korea government (MSIT) (2020R1C1C1014664), Republic of Korea; 2021 Hongik University Research Fund, Republic of Korea. 

#### **Appendix A. Supplementary data** 

Supplementary data to this article can be found online at https://doi. org/10.1016/j.cej.2021.134233. 

#### **References** 

- [1] R. Lindsey, Climate change: atmospheric carbon dioxide, NOAA Clim. Gov, 

   - Maryland, News Featur. Underst. Clim. 14 (2020). 

- [2] T.-W. Kim, K. Lee, R.A. Feely, C.L. Sabine, C.-T. Chen, H.J. Jeong, K.Y. Kim, Prediction of Sea of Japan (East Sea) acidification over the past 40 years using a multiparameter regression model, Global Biogeochem. Cycles. 24 (3) (2010) n/ a–n/a, https://doi.org/10.1029/2009GB003637. 

- [3] C. Qilu, W.U. Xueling, X.U. ligen, L. Hui, Z. Yuhua, Z. Qifa, High-quality, ecologically sound remediation of acidic soil using bicarbonate-rich swine wastewater, Sci. Rep. 7 (1) (2017), https://doi.org/10.1038/s41598-017-12373-9. 

- [4] N. Liu, Y. Yang, F. Li, F. Ge, Y. Kuang, Importance of controlling pH-depended dissolved inorganic carbon to prevent algal bloom outbreaks, Bioresour. Technol. 220 (2016) 246–252, https://doi.org/10.1016/j.biortech.2016.08.059. 

- [5] M.D. Eisaman, K. Parajuly, A. Tuganov, C. Eldershaw, N. Chang, K.A. Littau, CO2 extraction from seawater using bipolar membrane electrodialysis, Energy Environ. Sci. 5 (2012) 7346–7352, https://doi.org/10.1039/c2ee03393c. 

- [6] N. Kim, J. Jeon, J. Elbert, C. Kim, X. Su, Redox-mediated electrochemical desalination for waste valorization in dairy production, Chem. Eng. J. 428 (2022), 131082, https://doi.org/10.1016/j.cej.2021.131082. 

- [7] C. Qilu, X. Ligen, C. Fangmin, P. Gang, Z. Qifa, Bicarbonate-rich wastewater as a carbon fertilizer for culture of Dictyosphaerium sp. of a giant pyrenoid, J. Clean. Prod. 202 (2018) 439–443, https://doi.org/10.1016/j.jclepro.2018.08.066. 

- [8] X. Qi, S. Wu, Z. Wang, Z. Zuo, R. Dong, Seasonal and daily emissions of methane and carbon dioxide from a pig wastewater storage system and the use of artificial vermiculite crusts, Biosyst. Eng. 131 (2015) 15–22, https://doi.org/10.1016/j. biosystemseng.2014.12.009. 

- [9] M.B. Vanotti, A.A. Szogi, C.A. Vives, Greenhouse gas emission reduction and environmental quality improvement from implementation of aerobic waste treatment systems in swine farms, Waste Manag. 28 (2008) 759–766, https://doi. org/10.1016/j.wasman.2007.09.034. 

- [10] V.E. Escalante-Estrada, M.A. Garzon-Zú´ niga, S. Valle-Cervantes, J.B. P˜ aez-Lerma, ´ Swine wastewater treatment for small farms by a new anaerobic-aerobic 

6

<!-- page 7 -->
_Chemical Engineering Journal 431 (2022) 134233_ 

_S. Han et al._ 

biofiltration technology, Water, Air, Soil Pollut. 230 (2019) 145, https://doi.org/ 10.1007/s11270-019-4200-3. 

- [11] K. Fang, H. Gong, W. He, F. Peng, C. He, K. Wang, Recovering ammonia from municipal wastewater by flow-electrode capacitive deionization, Chem. Eng. J. 348 (2018) 301–309, https://doi.org/10.1016/j.cej.2018.04.128. 

- [12] H. Wang, H. Xiong, Z. Hui, X. Zeng, Mixotrophic cultivation of Chlorella pyrenoidosa with diluted primary piggery wastewater to produce lipids, Bioresour. Technol. 104 (2012) 215–220, https://doi.org/10.1016/j.biortech.2011.11.020. 

- [13] K. Fang, W. He, F. Peng, K. Wang, Ammonia recovery from concentrated solution by designing novel stacked FCDI cell, Sep. Purif. Technol. 250 (2020) 117066, https://doi.org/10.1016/j.seppur.2020.117066. 

- [14] C. Zhang, J. Ma, J. Song, C. He, T.D. Waite, Continuous ammonia recovery from wastewaters using an integrated capacitive flow electrode membrane stripping system, Environ. Sci. Technol. 52 (24) (2018) 14275–14285, https://doi.org/ 10.1021/acs.est.8b0274310.1021/acs.est.8b02743.s001. 

- [15] C. Zhang, J. Ma, T.D. Waite, Ammonia-rich solution production from wastewaters using chemical-free flow-electrode capacitive deionization, ACS Sustain. Chem. Eng. 7 (7) (2019) 6480–6485, https://doi.org/10.1021/ acssuschemeng.9b0031410.1021/acssuschemeng.9b00314.s001. 

- [16] L. Fan, G. Wang, W. Wang, G. Shi, F. Yang, X. Rui, Investigations on the properties of NH4HCO3 filled natural rubber based magnetorheological elastomers (MREs), Mater. Res. Express. 5 (4) (2018) 045307, https://doi.org/10.1088/2053-1591/ aab79e. 

- [17] D. Drapanauskaite, R.M. Handler, N. Fox, J. Baltrusaitis, Transformation of liquid digestate from the solid-separated biogas digestion reactor effluent into a solid nh4hco3 fertilizer: sustainable process engineering and life cycle assessment, ACS Sustain. Chem. Eng. 9 (1) (2021) 580–588, https://doi.org/10.1021/ acssuschemeng.0c0837410.1021/acssuschemeng.0c08374.s001. 

- [18] Y. Zhai, B. Ma, Y. Zhang, X. Ren, H. Wu, F. Qian, W. Yang, G. Liu, Q. Zhu, Effects of NH4HCO3 contents on the properties of SiC porous ceramics reinforced with whiskers, Ceram. - Silikaty. 63 (2019) 232–238, https://doi.org/10.13168/ cs.2019.0015. 

- [19] E. Thompson Brewster, J. Jermakka, S. Freguia, D.J. Batstone, Modelling recovery of ammonium from urine by electro-concentration in a 3-chamber cell, Water Res. 124 (2017) 210–218, https://doi.org/10.1016/j.watres.2017.07.043. 

- [20] J. Jermakka, E. Thompson Brewster, P. Ledezma, S. Freguia, Electro-concentration for chemical-free nitrogen capture as solid ammonium bicarbonate, Sep. Purif. Technol. 203 (2018) 48–55, https://doi.org/10.1016/j.seppur.2018.04.023. 

- [21] P. Ledezma, J. Jermakka, J. Keller, S. Freguia, Recovering nitrogen as a solid without chemical dosing: bio-electroconcentration for recovery of nutrients from urine, Environ. Sci. Technol. Lett. 4 (3) (2017) 119–124, https://doi.org/10.1021/ acs.estlett.7b0002410.1021/acs.estlett.7b00024.s001. 

- [22] A. Epshtein, O. Nir, L. Monat, Y. Gendel, Treatment of acidic wastewater via fluoride ions removal by SiO2 particles followed by phosphate ions recovery using flow-electrode capacitive deionization, Chem. Eng. J. 400 (2020) 125892, https:// doi.org/10.1016/j.cej.2020.125892. 

- [23] C. Zhang, X. Cheng, M. Wang, J. Ma, R. Collins, A. Kinsela, Y. Zhang, T.D. Waite, Phosphate recovery as vivianite using a flow-electrode capacitive desalination (FCDI) and fluidized bed crystallization (FBC) coupled system, Water Res. 194 (2021) 116939, https://doi.org/10.1016/j.watres.2021.116939. 

- [24] L. Xu, R. Ding, Y. Mao, S. Peng, Z. Li, Y. Zong, D. Wu, Selective recovery of phosphorus and urea from fresh human urine using a liquid membrane chamber integrated flow-electrode electrochemical system, Water Res. 202 (2021) 117423, https://doi.org/10.1016/j.watres.2021.117423. 

- [25] K. Luo, Q. Niu, Y. Zhu, B. Song, G. Zeng, W. Tang, S. Ye, J. Zhang, M. Duan, W. Xing, Desalination behavior and performance of flow-electrode capacitive 

deionization under various operational modes, Chem. Eng. J. 389 (2020), 124051, 

https://doi.org/10.1016/j.cej.2020.124051. 

- [26] S. Il Jeon, H.R. Park, J.G. Yeo, S. Yang, C.H. Cho, M.H. Han, D.K. Kim, Desalination via a new membrane capacitive deionization process utilizing flow-electrodes, Energy Environ. Sci. 6 (2013) 1471–1475, https://doi.org/10.1039/c3ee24443a. 

- [27] S.-I. Jeon, J. Lee, K. Jo, C. Kim, C. Lee, J. Yoon, Novel reuse strategy in flowelectrode capacitive deionization with switch cycle operation to enhance desalination performance, Environ. Sci. Technol. Lett. 6 (12) (2019) 739–744, https://doi.org/10.1021/acs.estlett.9b0054110.1021/acs.estlett.9b00541.s001. 

- [28] L. Xu, Y. Mao, Y. Zong, D. Wu, Scale-up desalination: Membrane-current collector assembly in flow-electrode capacitive deionization system, Water Res. 190 (2021), 116782, https://doi.org/10.1016/j.watres.2020.116782. 

- [29] C. Zhang, J. Ma, L. Wu, J. Sun, L.I. Wang, T. Li, T.D. Waite, Flow electrode capacitive deionization (fcdi): recent developments, environmental applications, and future perspectives, Environ. Sci. Technol. 55 (8) (2021) 4243–4267, https:// doi.org/10.1021/acs.est.0c0655210.1021/acs.est.0c06552.s001. 

- [30] C. He, J. Ma, C. Zhang, J. Song, T.D. Waite, Short-circuited closed-cycle operation of flow-electrode cdi for brackish water softening, Environ. Sci. Technol. 52 (16) (2018) 9350–9360, https://doi.org/10.1021/acs.est.8b0280710.1021/acs. est.8b02807.s001. 

- [31] S. Porada, R. Zhao, A. Van der Wal, V. Presser, P.M. Biesheuvel, Review on the science and technology of water desalination by capacitive deionization, Prog. Mater. Sci. 58 (2013) 1388–1442, https://doi.org/10.1016/j. pmatsci.2013.03.005. 

- [32] A.H. Galama, J.W. Post, M.A. Cohen Stuart, P.M. Biesheuvel, Validity of the boltzmann equation to describe donnan equilibrium at the membrane–solution interface, J. Memb. Sci. 442 (2013) 131–139, https://doi.org/10.1016/j. memsci.2013.04.022. 

- [33] S.C. Yang, J. Choi, J.-G. Yeo, S.-I. Jeon, H.-R. Park, D.K. Kim, Flow-electrode capacitive deionization using an aqueous electrolyte with a high salt concentration, Environ. Sci. Technol. 50 (11) (2016) 5892–5899, https://doi.org/10.1021/acs. est.5b0464010.1021/acs.est.5b04640.s001. 

- [34] P. Liang, X. Sun, Y. Bian, H. Zhang, X. Yang, Y. Jiang, P. Liu, X. Huang, Optimized desalination performance of high voltage flow-electrode capacitive deionization by adding carbon black in flow-electrode, Desalination. 420 (2017) 63–69, https:// doi.org/10.1016/j.desal.2017.05.023. 

- [35] Z. Zeng, M. Zhang, D. Kang, Y. Li, T. Yu, W. Li, D. Xu, W. Zhang, S. Shan, P. Zheng, Enhanced anaerobic treatment of swine wastewater with exogenous granular sludge: Performance and mechanism, Sci. Total Environ. 697 (2019), 134180, https://doi.org/10.1016/j.scitotenv.2019.134180. 

- [36] H. Li, J. Gao, Q. Du, J. Shan, Y.U. Zhang, S. Wu, Z. Wang, Direct CO2 electroreduction from NH4HCO3 electrolyte to syngas on bromine-modified Ag catalyst, Energy. 216 (2021) 119250, https://doi.org/10.1016/j. energy.2020.119250. 

- [37] G.B. Ramírez-Rodríguez, M. Iafisco, A. Tampieri, J. Gomez-Morales, J.M. Delgado- ´ Lopez, pH-responsive collagen fibrillogenesis in confined droplets induced by ´ vapour diffusion, J. Mater. Sci. Mater. Med. 25 (10) (2014) 2305–2312, https:// doi.org/10.1007/s10856-014-5189-1. 

- [38] S. Yang, H. Kim, S. Jeon, J. Choi, J. Yeo, H. Park, J. Jin, D.K. Kim, Analysis of the desalting performance of flow-electrode capacitive deionization under shortcircuited closed cycle operation, Desalination. 424 (2017) 110–121, https://doi. org/10.1016/j.desal.2017.09.032. 

- [39] T. Zhao, B.O. Guo, Q. Li, F. Sha, F. Zhang, J. Zhang, Highly efficient co2 capture to a new-style co2-storage material, Energy & Fuels. 30 (8) (2016) 6555–6560, https://doi.org/10.1021/acs.energyfuels.6b0044310.1021/acs. energyfuels.6b00443.s001. 

7
