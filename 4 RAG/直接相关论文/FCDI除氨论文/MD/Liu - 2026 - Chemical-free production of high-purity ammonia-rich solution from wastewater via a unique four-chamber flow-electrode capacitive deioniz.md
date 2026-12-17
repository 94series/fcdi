<!-- page 1 -->
Chemical Engineering Journal 540 (2026) 177629 



<!-- Start of picture text -->
re<br>ELSEVIER<br><!-- End of picture text -->

Contents lists available at ScienceDirect 

# Chemical Engineering Journal 

journal homepage: www.elsevier.com/locate/cej 



<!-- Start of picture text -->
=<br><!-- End of picture text -->

Chemical-free production of high-purity ammonia-rich solution from wastewater via a unique four-chamber flow-electrode capacitive deionization system coupled with hydroxide exchange membrane/ monovalent cation-selective membrane 



<!-- Start of picture text -->
®<br><!-- End of picture text -->

## Qilin Liu<sup>a,*</sup> , Yan Lei<sup>a</sup> , Xingtao Xu<sup>b,*</sup> 

a _School of Materials and Environmental Engineering, Chengdu Technological University, Chengdu, 611730, China_ b _Marine Science and Technology College, Zhejiang Ocean University, Zhoushan, Zhejiang, 316022, China_ 

|A R T I C L E I N F O|A B S T R A C T|
|---|---|
|_Keywords:_<br>Flow-electrode capacitive deionization<br>Ammonia recovery<br>Ammonia-rich solution production<br>Hydroxide exchange membrane<br>Monovalent cation exchange membrane|Traditional ammonia nitrogen recovery technologies such as air stripping, struvite precipitation, and electro-<br>chemical separation often rely on chemicals and have high energy consumption, with low added value of<br>ammonium salt. Flow electrode capacitive deionization (FCDI) shows great promise in ammonia nitrogen re-<br>covery, but it also faces challenges such as the mixture of ammonium salts and electrodes, membrane fouling,<br>and subsequent separation. Here, a unique four-chamber FCDI system based on hydroxide exchange membrane<br>(HEM) and monovalent cation exchange membrane (MCEM) were constructed to selectively permeation OH<sup>−</sup><br>and recover NH4<br>+ from wastewater and produce high-purity ammonia solution in situ with chemical-free and<br>subsequent separation and purification. During the charging process, MCEM can effectively intercept multivalent<br>cations (e.g., Ca<sup>2+</sup>, Mg<sup>2+</sup>) to reduce the membrane fouling, while allowing monovalent cations (e.g., NH4<br>+) to<br>electro-migrate to the concentration chamber. The Faradaic reactions (such as oxygen reduction reaction) that<br>occurs in the cathode chamber generates OH<sup>−</sup>which migrates to the concentration chamber. There, it deprot-<br>onates NH4<br>+ to form NH₃(aq), and then it is enriched in the concentration chamber, enabling the acquisition of a<br>high-purity ammonia solution without further separation. The results show that under the optimal operating<br>conditions, the continuous removal of NH4<br>+-N from synthetic wastewater can be archived for 12 h (with an<br>average removal rate of up to 50% per hour) and an ammonia-rich solution can be produced (with a purity of up<br>to 90%), with relatively low energy consumption (14.86 kWh/kg N). When dealing with actual domestic sewage<br>and coal gasification gray water, the system also exhibits good ammonia recovery performance, low energy<br>consumption and the ability to remove some organic carbon simultaneously. The HEM/MCEM-FCDI four-<br>chamber cell developed in this study provides a feasible and efficient way for the resource utilization of ammonia<br>nitrogen in wastewater, with low energy consumption and easy product recovery.|



### **1. Introduction** 

Ammonia (NH3), as a foundational feedstock in the fields of nitrogen fertilizer production, basic chemical synthesis and hydrogen energy carriers, has an annual global consumption exceeding hundreds of million tons [1–4]. At present, the industrial synthesis of NH3 mainly relies on the Haber-Bosch process, which needs to be produced under high temperatures (350–550<sup>◦</sup> C) and high pressures (15–35 atm) [2]. The process not only has high energy consumption but also, due to its reliance on hydrogen produced from fossil fuels, results in significant 

carbon emissions. On the other hand, in the process of producing nitrogen fertilizer and producing sodium carbonate from compound alkali, a large amount of NH3 is wasted and discharged in the form of ammonium (NH4+)-containing wastewater [5–9]. It is reported that in China alone, the ammonia nitrogen lost through wastewater each year exceeds more than 10 million tons [1]. This not only causes serious waste of nitrogen resources, but also leads to environmental problems such as eutrophication of water bodies. Therefore, recovering the wastewater containing NH4+ and converting it specifically into high-value NH3 has dual significance in terms of resources and environment. It can facilitate 

* Corresponding authors. 

_E-mail addresses:_ lqlin0129@163.com (Q. Liu), xingtao.xu@zjou.edu.cn (X. Xu). 

https://doi.org/10.1016/j.cej.2026.177629 

Received 18 March 2026; Received in revised form 5 May 2026; Accepted 21 May 2026 Available online 22 May 2026 1385-8947/© 2026 Published by Elsevier B.V.

<!-- page 2 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al._ 

nitrogen recycling, alleviate the environmental pressure of the ammonia synthesis industry, and control water pollution. 

Over the past few decades, among the technologies for removing/ recycling ammonia nitrogen from wastewater, the most representative methods include struvite precipitation, reverse osmosis (RO), air stripping, and (bio)electrochemical methods, and so on [10,11]. The struvite precipitation method is carried out under a pH range of 8.5–10.5, where magnesium salts (such as MgCl2) are added to react NH+4 and PO34− with a molar ratio of Mg:N: _P_ = 1:1:1 to form a precipitate [12]. However, this method requires relatively expensive magnesium sources and alkali agents, and it generally exhibits good economic viability only when the phosphate concentration in the wastewater exceeds 100 mg/L [10,13]. Although RO can efficiently concentrate ammonia nitrogen and achieve water recovery, its membrane has high a retention rate for all cations, resulting in limited product purity and reduced economic value [14–16]. In addition, this process consumes a large amount of energy and the membrane is prone to scaling [14,17]. The air stripping method removes NH3 from wastewater using hot air, and it is then absorbed by acid to be converted into ammonium salts [8,18–22]. However, this method has issues such as high operational costs, the need to continuously add acid solutions (e.g., sulfuric acid) and scaling of the packing tower [18]. (Bio) electrochemical technology utilizes an electric field to drive the migration of NH4+ and converts it into NH3 under alkaline conditions at the cathode. Often, it requires to be coupled with subsequent steps such as air stripping to recover [10,23,24]. Although this technology can largely avoid the additional addition of alkaline chemicals (by relying on hydrogen evolution at the cathode to generate alkalinity), the ammonia flux is generally a low and acid absorption is required afterwards to fix it as ammonium products, thereby increasing the system complexity and operational costs [10]. Therefore, developing a simple, economical, and scalable technology to selectively separate NH+4 from wastewater and directly convert it into a high-purity ammonia solution has become an important research direction in this field. 

Recently, capacitive deionization (CDI) technology has become a promising electrochemical water treatment technology due to its advantages such as no secondary pollution, low operating expenses, high efficiency, and good environmental compatibility [25–30]. However, the adsorption capacity of CDI and membrane capacitive deionization (MCDI) composed of static electrodes is limited. By preparing the active substance into suspended carbon particles as electrodes, namely flowelectrode capacitive deionization (FCDI), the problems of CDI and MCDI can be efficiently solved [31–33]. Due to its high ion adsorption capacity and the ability to directionally concentrate and recover specific ions, the FCDI technology has received more extensive attention in recent years [34]. Previous studies have confirmed that FCDI can be used to recover ammonia nitrogen from various wastewaters and convert it into ammonium salts [10,31,34,35]. However, this process typically requires the introduction of acid in subsequent steps for absorption and fixation, which leads to additional consumption of chemical reagents, increasing the operational costs and process complexity. Additionally, the value of the final products from existing recycling processes is generally limited. For instance, the market price of common agricultural fertilizer ammonium sulfate is approximately ~0.13 USD/ kg [10,11]. While NH3 itself, as a fundamental chemical raw material, is widely used in industries such as textiles, plastics, food, and water treatment, it has a relatively high added value. Previous researchers have achieved the production of ammonia-rich solutions without external chemical reagents by regulating the pH-dependent equilibrium of NH4+/NH3 based on FCDI. However, the removal rate of this system is limited at low ammonia nitrogen concentrations (~43 mg/L NH+4 -N) (about 50%) and it is difficult to effectively treat wastewater with at high ammonium concentrations [10]. Furthermore, after the obtained ammonia-rich solution is mixed with carbon electrode particles, subsequent solid-liquid separation is required to obtain a pure product. To improve the treatment effect of high-concentration ammonium-containing wastewater, some researchers have tried to couple a monovalent 

cation exchange membrane in FCDI, which effectively alleviates membrane scaling and achieves the generation of ammonia-rich solution [11]. Another study involved the construction of a four-chamber FCDI unit, which simultaneously achieved ammonia nitrogen recovery and water softening [36]. Although the above work made progress in inhibiting membrane scaling and improving ammonia nitrogen selectivity, carbon particles still mixed in the products, and subsequent solidliquid separation steps were necessary to obtain the final product. This additional process not only increased processing costs, but also restricted the advancement of the technology towards large-scale application. 

To solve the above problems, a monovalent cation exchange membrane (MCEM) was introduced into the short-circuited closed-cycle (SCC) chamber operational model of FCDI cell, and a particular fourchamber FCDI unit was constructed. This design not only improved the selectivity of NH+4 , alleviated calcium/magnesium scaling problem, but also prevented the mixing of the ammonium-rich solution and carbon particles. Usually, the operation of FCDI is accompanied by many Faraday reactions, such as the oxygen reduction reaction (ORR) of dissolved oxygen [26,28,37]. Traditional CDI/FCDI is seen as a disadvantage because it increases energy consumption and interferes with ion recovery [26,28]. However, this reaction can be cleverly used for the recovery of NH+4 from wastewater and the conversion of NH3 solutions. The cathode ORR continuously generates OH<sup>−</sup> in situ and selectively migrates to the concentration chamber via an alkaline anion exchange membrane (AEM). The quaternary ammonium group in the alkaline membrane construct a hydrogen bonding network to build an efficient transport path for OH<sup>−</sup> , and the low hydration energy of OH<sup>−</sup> itself synergistically makes its transmembrane migration rate significantly better than that of other anions. NH4+ deprotonates to NH3, thereby enabling the production of ammonia-rich solutions without the need for additional chemical reagents. Therefore, by simulating ammoniumcontaining wastewater to determine the optimal operating conditions, the effects of carbon content, voltage and hydraulic retention time (HRTs) on the recovery performance and selectivity of NH+4 -N were systematically investigated. Subsequently, long-term continuous operation experiments were carried out under optimal conditions to evaluate the stability and scaling potential of the system. Finally, practical feasibility tests were carried out on low-concentration and high concentration ammonium-containing wastewater. This study aims to construct a four-chamber FCDI system based on MCEM, alkaline AEM and AEM, utilizing the in-situ generation of OH<sup>−</sup> through cathodic ORR and water decomposition to achieve the green preparation of rich ammonia solutions with high selectivity and chemical-free. 

### **2. Materials and methods** 

### _2.1. Chemicals_ 

Ammonium chloride (NH4Cl, AR), sodium chloride (NaCl, AR), magnesium chloride (MgCl2, AR), calcium chloride (CaCl2, AR), sodium sulfate (Na2SO4, AR), ferric chloride (FeCl3⋅6H2O, AR) and potassium chloride were purchased from Chengdu Cologne Chemical Reagents Co., Ltd. China. Commercial activated carbon (AC, YEC-8 A, ≥99.4%) was obtained from Fuzhou Yihuan Carbon Co., LTD., China. Conductive carbon black (RC-69, ≥99.5%) is obtained through Tianjin Jinlin New Material Technology Co., LTD., China. All chemical agents used in the experiment were not further purified. The ultrapure water used in the experiment was made by the laboratory. 

### _2.2. FCDI configuration_ 

The structure of the improved FCDI unit is based on our previous research [33], as shown in Fig. 1a. The unit features a four-chamber design that includes an anode chamber, a feed-water chamber, a concentration chamber, and a cathode chamber. The main structure consists 

2

<!-- page 3 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 



<!-- Start of picture text -->
a Feed-water chamber. Concentration chamber<br>+— AEM<br>Flow,<br>electrode<br>I "l mt |) iV<br>Flow<br>electrode<br>~.<br>'<br>4 Z ' |<br>ii HEM '<br>Organic glass plate t 1 chaps \<br>Land IV-Flow electrode chamber |MCEM| current collector Silicone gasket<br>'<br>ieee<br>~*  Ammonia-rich solution production process ‘<br>b ca < . . . . ‘ x<br>,/ Electron transfer reaction ; Step 1: Charging process Step 2: Discharging process “sy \<br>i eo. a High pH NH,(aq) 1<br>' —ee ®ee '<br>1 % Oe es 1<br>' —~@ @ e !<br>: 2 @@ '<br>* @<br>1 —@ @ a @ H<br>i ite © e e '<br>'' FeCy  @e @ee-- ij<br>\ Cathodea chamber Concentrationchamber Con c entrationhamber ‘1<br>Dissolved Oxygen™™! MCEM BE Activated carbon particle we<br><!-- End of picture text -->

**Fig. 1.** Schematic of (a) the FCDI unit structure and (b) the charging/discharging process of selective ammonia recovery and the production process of ammoniarich solution. 

of two plexiglass plates, two silicone rubber gaskets, two graphite plates, and three ion exchange membranes (i.e., one AEM (LE-HoAM Grion 1204, Hangzhou Grion Environmental Technology Co., Ltd., China), one alkaline AEM (PiperlON™-A20, Versogen, American) and one MCEM (CIMS, Astom, Japan)). On the two graphite plates serving as current collectors, there are engraved with square channels (2 mm wide, 1 mm deep, and 10 mm long) to circulate the carbon particle suspension, forming a flowable electrode. The MCEM is used to block polyvalent cations (such as Ca<sup>2+</sup> , Mg<sup>2+</sup> , Fe<sup>3+</sup> , etc.), and then selectively recover monovalent ions such as ammonia nitrogen. The alkaline AEM can maximize the transmembrane transport of OH<sup>−</sup> in the cathode chamber into the concentration chamber, causing the NH+4 to deprotonate and generating NH3(aq). The feed-water chamber is used to provide ammonia nitrogen wastewater and produce fresh water, and the concentration chamber is used for ammonia nitrogen recovery and production of ammonia-rich solutions. The contact area between the current collector and each membrane is 48.5 cm<sup>2</sup> , while the effective contact area of the flow channel with and each membrane is 21.4 cm<sup>2</sup> . 

### _2.3. Experimental procedure_ 

The synthesized wastewater containing ~1000 mg/L NaCl, ~100 mg/L CaCl2, and ~ 43 mg/L NH+4 -N was introduced into the feed-water chamber in circulation/single-pass mode. The concentration chamber was introduced distilled water without any chemicals to form a closed loop. The carbon particles in the flow electrode are composed of activated carbon and carbon black with a mass ratio of 9:1. During the experiment, 50 mL of positively charged and 50 mL negatively charged flow-electrode particles (when charging the graphite current collector is connected to the anode and cathode of the DC power supply, as shown in Fig. 1a) were continuously circulated between the FCDI cell and the stirred reservoir outside, respectively. The hydraulic retention time (HRTs) is optimized by adjusting the rate at which wastewater enters the feed-water chamber. The strength of the applied electric field (1.2, 1.6, 2.0, 2.4 V) is adjusted to achieve the optimal working voltage. Three carbon content levels of flow electrodes (flow-electrode slurry formulated with 2.5, 5.0, 10 wt% carbon electrodes in ultrapure water with a conductivity of _>_ 18.2 MΩ⋅cm) were tested to evaluate their impact on ammonium recovery performance. Subsequently, a continuous operation was carried out using a flow electrode with a carbon content of 5 wt 

3

<!-- page 4 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 

% to investigate its potential application in actual production and to consider the recovery performance of ammonia nitrogen during the discharge process. Using the actual municipal domestic sewage (discharged from a local anaerobic membrane bioreactor) and synthesized coal gasification gray water containing high concentrations of ammonium, further experiments on preparation of ammonia-rich solutions by FCDI. 

### _2.4. Ammonia-rich solution production_ 

In the four-chamber FCDI cell constructed with coupled MCEM, the production process of ammonia-rich solutions is mainly achieved through two steps (charging and discharging), as shown in Fig. 1b. The operating mechanism of the improved FCDI unit is based on two continuous charging-discharging stages, aiming to efficiently recover and enrich ammonia. In the charging stage (i.e., step 1), the monovalent cations (e.g., NH4+, Na+, etc.) in the feed-water chamber are selectively electromigrated by MCEM to the concentration chamber, achieving the initial enrichment of NH4+. Meanwhile, the polyvalent cations (e.g., Ca<sup>2+</sup> , Mg<sup>2+</sup> , etc.) are effectively intercepted by MCEM. Additionally, because of dissolved oxygen, an oxygen reduction reaction (ORR) occurs in the cathode chamber, producing OH<sup>−</sup> , causing an increase in the pH of the chamber. The OH<sup>−</sup> in the cathode chamber further selective migrates to the concentration chamber, prompting some NH+4 to be converted into free ammonia (NH3). Meanwhile, in the concentration chamber, in addition to NH3, there are also more monovalent metal ions (such as Na<sup>+</sup> , K<sup>+</sup> , etc.). After entering the discharge. 

stage (i.e., step 2), the reverse low voltage is applied to reverse the electrode polarity, driving the residual monovalent metal ions in the concentration chamber and the unprotonated NH+4 in the concentration chamber to migrate back to the feed-water chamber, thereby achieving further purification and concentration of ammonia in the concentration chamber. This two-step operation can directly obtain highconcentration and high-purity ammonia-rich solutions without introducing additional solid-liquid separation steps, significantly simplifying the process and improving operational feasibility. 

the flow electrode (0.00214 m<sup>2</sup> ), and I is the current density ( _I_ = _i/A_ , A/ m<sup>2</sup> ). The energy consumption (E, kWh/kg N) during ammonia recovery can be calculated using the following equation [32]: 



where _v_ is the applied window (V), _i_ is the current (A) during the charging process, _t_ is the time (s) used in the charging process, _C0_ and _Ct_ are the NH4+-N concentration (mg/L) at the initial stage and at time _t_ respectively, and _V_ is the solution volume (L). 

The removal efficiency (η, %) of specific ions during ammonia nitrogen recovery is calculated by the following formula [13,30]: 





where _ηNH_ +4<sup>−</sup><sup>_N_and</sup><sup>_ηNa_+are the removal efficiencies of NH</sup> +<sup>4</sup> -N and Na+, respectively. The product purity (P, %) of the NH+4 -N (and NH3-N) recovered in the concentration chamber is an important parameter to measure the performance characteristics of FCDI, and it is calculated as follows [11]: 



where _MNH_<sup>+</sup> 4<sup>and</sup><sup>_Mi_represent the amount (mmol) of NH</sup> +<sup>4</sup> and specific ions (such as NH4+, Na+, Ca2+, etc.), respectively. 

The average salt migration rate (ASMR, μmol/cm<sup>2</sup> ⋅min) from the concentration chamber to the feed-water chamber during the discharge process can be calculated using the following formula [11]: 



### _2.5. Analytical methods and calculations_ 

The conductivity of the solution in the feed water room and the concentration chamber was measured by a conductivity meter (DDS608, Chengdu Century Ark, China), and the data was transmitted to a computer for recording. The electric drive was provided by an electrochemical workstation (CS310M, Wuhan Koster, China), and the current transients during the charging process were recorded. The pH change of the solution in the concentration chamber was determined by a pH meter (pH-BTA, Vernier, USA). Samples were taken at 0, 20, 40, 60, 80, and 90 min during charging, and samples were collected at 10 min intervals during discharging. NH4+-N, Na+, and K+ were determined using an ion chromatograph (ICS-300, Dionex, USA). Ca<sup>2+</sup> , Mg<sup>2+</sup> , Fe<sup>3+</sup> , and Al<sup>3+</sup> were determined by inductively coupled plasma emission spectroscopy (ICP-OES, Agilent 5110, USA). Total organic carbon (TOC) in the real wastewater was measured by a total organic carbon analyzer (TOC-L, SHIMADZU, Japan). Charge efficiency and energy loss are two key parameters for evaluating the performance of FCDI units. The charge efficiency (Λ, %) expression is as follows [18]: 



where _ni_ represents the charge of a specific ion (e.g., Na<sup>+</sup> and Ca<sup>2+</sup> are 1 and 2, respectively), _f_ is the wastewater flow rate (m<sup>3</sup> /s), _F_ is the Faraday constant (96,485C/mol), _Mi_ is the molar mass of ion _i_ (g/mol), _A_ is the effective contact area between the ion exchange membrane and 

where C0, con and Ct, con are the initial concentrations of salt ions in the concentration chamber and the concentrations (μmol/L) corresponding to the discharge time t (min), respectively. 

### **3. Results and discussion** 

### _3.1. Optimization of FCDI cell_ 

### _3.1.1. Effects of carbon content in flow electrode_ 

Fig. 2 illustrates the effects of different carbon contents in flow electrodes on the removal performance and selectivity of NH+4 . When the charging voltage was 2.0 V and the HRT was 1.5 min, increasing the carbon content helped to increase the removal efficiency of NH+4 (Fig. 2a). It is worth noting that the removal efficiency of multivalent cations such as Mg<sup>2+</sup> was close to zero at all carbon contents, indicating that MCEM could effectively block its transmembrane migration. As shown in Fig. 2b, the selectivity of ammonia to Na<sup>+</sup> was always higher than 1.4. This was mainly due to the smaller weight of NH+4 (~18 vs ~23 g/mol) and the smaller hydration radius (3.31 Å vs 3.58 Å) [18,30,33]. The selectivity of ammonia to Ca<sup>2+</sup> exceeded 22, which was because MCEM efficiently retained multivalent cations and Ca<sup>2+</sup> had a large hydration and weight (4.28 Å, ~40 g/mol). Meanwhile, the selectivity of ammonia for Na<sup>+</sup> and Ca<sup>2+</sup> could also be maintained above 1.3, indicating that NH4+ was more preferentially electrostatically migrated to the concentration. 

chamber than other ions. Additionally, increasing the carbon content can significantly reduce the energy consumption of FCDI cell and 

4

<!-- page 5 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 



<!-- Start of picture text -->
a” I<br>= a0<br>3 20<br>a)= 2 15<br>a) 3<br>53<br>—<br>220 5<br>a)§ °<br>25 5 10 25 5 10<br>Carbon conten (wt%) Carbon content (wt%)<br>Ci00 osq™<br>- Air saturation Nitrogen purging<br>a)<br>20 = NHN : t<br>Foo Bg |<br>3 aie H :<br>§ wo 58 f fore<br>A oe° aH<br>3 10> H<br>£20620 : :<br>s<br>a'<br>0 25 5.0 10 0 ° .<br>Carbon content (wt%) Nitrogen species<br><!-- End of picture text -->

**Fig. 2.** The changes in carbon content (i.e., 2.5 wt%, 5 wt% and 10 wt%) in the flow electrode correspond to (a) the removal efficiency of NH+4 , Na+ and Ca2+, (b) the selectivity of NH4+, (c) the charge efficiency and energy consumption during the ammonia recovery process, and (d) the distribution of nitrogen species (with a carbon content of 5 wt%) in the concentration chamber after charging is complete. Experimental conditions: Charging voltage = 2.0 V; HRT = 1.5 min, Charging time = 90 min, Feed-water volume = 100 mL, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, Feed-water concentration = 1000 mg/L NaCl, 100 mg/L CaCl2, 43 mg/L NH+4 -N. The error assessment of all test results was based on three parallel replicates. 

improve the charge utilization efficiency (Fig. 2c). When the carbon content was 2.5 wt%, 5 wt% and 10 wt%, the corresponding energy consumption was 35.53, 26.31 and 24.73 kWh/kg N, respectively. Flow electrodes with a higher carbon content (e.g., 10 wt%) are beneficial for enhancing capacitance effects and inhibiting the Faraday processes [11,18], while maintaining relatively stable system pH (Fig. S1). In general, increasing the carbon content. 

in the flow electrode can enhance the ion removal and ammonia recovery performance of the FCDI system. The is mainly attribute to the closer direct contact between carbon particles, which forms a 3D conductive network, facilitating the transfer of ions/electrons and reducing the internal resistance of the FCDI cell [11,18]. However, when the carbon content increased from 5 wt% to 10 wt%, the removal/recovery efficiency of NH4+ did not further improve significantly (Fig. 2a). In addition, excessive carbon content can reduce the fluidity of the electrode slurry, increase the risk of clogging of pipelines and runners, and easily cause carbon deposition on the AEM surface. Considering the charge utilization efficiency, system operation stability and membrane pollution control, the flow electrode with a carbon content of 5 wt% was used in the subsequent experiments of this study. To further verify the contribution of ORR to OH<sup>−</sup> generation and NH+4 deprotonation, we compared the distribution of NH+4 -N and NH3-N in the concentration chamber after 90 min of dissolved oxygen (air saturation) and N2 purge (oxygen-free) conditions (Fig. 2d). The results showed that the proportion of NH3-N in the concentrated area was ~70% under the condition of dissolved oxygen, while the proportion of NH3-N decreased to ~34% under the condition of no oxygen, and the proportion of NH+4 -N increased accordingly. This difference directly confirms that the OH<sup>−</sup> generated in situ in the cathode chamber is a key factor driving the conversion of NH4+ to NH3(aq). 

### _3.1.2. Effects of applied voltage_ 

As shown in Fig. 3a, since the hydration radius of NH+4 was smaller than that of Na<sup>+</sup> , the increase in applied voltage significantly promoted the removal of NH4+. Under the electric field drive, the migration efficiency of NH+4 was higher. In contrast, the removal rate of Ca2+ had always been lower than 4%, which was due to its large hydration radius and being effectively intercepted by MCEM. The ion-selectivity results (Fig. 3b) further showed that under the coexistence of Na<sup>+</sup> and Ca<sup>2+</sup> , NH4+ migrated preferentially to the concentration, confirming the system's good selectivity for NH4+. When the voltage increased from 2.0 V to 2.4 V, the removal efficiency of NH+4 did not. 

increase significantly, but the removal efficiency of Na<sup>+</sup> increased significantly, resulting in a decrease in the selectivity of NH+4 . The energy consumption analysis (Fig. 3c) shows that as the voltage gradually increased from 1.2 V to 2.4 V, the corresponding energy consumption increased to 10.25, 14.03, 26.31 and 44.75 kWh/kg N respectively. In addition, the Faraday reactions (such as ORR) occurring in the cathode chamber continuously generated OH<sup>−</sup> (Fig. 3d), which migrated to the concentration chamber, raising the pH and stabilizing above the pKb of NH4+, creating the necessary conditions for the conversion of NH+4 to NH3 solution. Based on the removal efficiency, ion selectivity, energy consumption and OH<sup>−</sup> generation efficiency, 2.0 V was determined as the optimal operating voltage. 

### _3.1.3. Effects of HRT_ 

As shown in Fig. 4a, the removal efficiency of NH+4 increased significantly with the extension of HRT. When the HRT increased from 0.5 min to 1.5 min, the NH4+ removal capacity increased from 64.24% to 85.98%, showing a strong positive correlation with HRT. This was mainly because the longer residence time provided more sufficient chance for ions to undergo electromigration from the feed chamber to the concentration chamber. However, when HRT was further extended 

5

<!-- page 6 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 



<!-- Start of picture text -->
a” b=<br>= 0 20<br>><br>H<br>z 60 g *<br>S 3 12<br>p40 4<br>3 os<br>5©20 4<br>2<br>°be pe bs = ° ia nal = 5<br>12 1.6 20 24 12 1.6 2.0 24<br>Applied potential (V) Applied voltage (V)<br>Cc 43<br>Zs d’ I<br>gz 1 E+<br>7) " oo ae<br>= 10 . a<br>5 $<br>S& 30<br>a xz? x<br>— o 8<br>2 20<br>© 7 —12V<br>8, 16<br>> 6 “20<br>2 ~24V<br>wuay 12 16 2.0 24 5 0 20 40 60 80 100<br>Applied voltage (V) Charging time (min)<br><!-- End of picture text -->

**Fig. 3.** Variations of (a) NH4+, Na+ and Ca2+ removal efficiency, (b) NH+4 selectivity, (c) energy consumption during the charging process, and (d) changes in pH of the solution in the concentration chamber with respect to the applied voltage. Experimental conditions: carbon content = 5.0 wt%; HRT = 1.5 min, Charge time = 90 min, Feed-water volume = 100 mL, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, Feed-water concentration = 1000 mg/L NaCl, 100 mg/L CaCl2, 43 mg/L NH4+-N. All experimental results were evaluated through three parallel repeated experiments. 



<!-- Start of picture text -->
a‘ b”<br>Zw *<br>z 20<br>3° 2158<br>A B10<br>5e20 5<br>2<br>0<br>0.5_ 1.0-— 15— 20— o LON)05 Ar)10 18i ere20<br>HRT (min) HRT (min)<br>c= 50 d13<br>2= 40 12 2 $ +<br>= Ww Je L<br>=<br>c 30 10 y<br>3 ° /j<br>3 zr y<br>£ 20 o y<br>3s 8 }<br>2 0.5 min<br>8 10 Ty 1.0 min<br>2 6 «1.5 min<br>2 2.0 min<br>co 5<br>w 05 1.0 15 20 0 20 40 60 80 100<br>HRT (min) Time (min)<br><!-- End of picture text -->

**Fig. 4.** Variations of (a) NH4+, Na+ and Ca2+ removal efficiency, (b) NH+4 selectivity, (c) energy consumption during the charging process, and (d) changes in the pH of the solution in the concentration chamber as a function of HRT. Experimental conditions: carbon content = 5.0 wt%; voltage = 2.0 V, Charge time = 90 min, Feedwater volume = 100 mL, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, Feed-water concentration = 1000 mg/L NaCl, 100 mg/L CaCl2, 43 mg/L NH+4 -N. All the experimental results were derived from three parallel repeated experiments, and the error bars represent the standard deviation. 

6

<!-- page 7 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 

to 2.0 min, the increase in removal efficiency flattened out (removal efficiency ~88.12%), and the transmembrane migration of Na<sup>+</sup> increased, resulting in a decrease in the selectivity of NH4+ (Fig. 4b). Due to the introduction of MCEM, the migration of Ca<sup>2+</sup> was effectively inhibited, which not only significantly improved the purity of NH+4 in the concentration chamber, but also reduced the risk of membrane contamination caused by Ca(OH)2 deposition. From the perspective of energy consumption, when the HRT was extended from 0.5 min to 2.0 min, the energy consumption by ~3.3 times (from 13.12 kWh/kg N to 43.21 kWh/kg N) (Fig. 4c). Moreover, under all HRT conditions, the pH of the concentration chamber remained relatively stable (Fig. 4d), which could continue to provide the OH<sup>−</sup> required for NH4+ deprotonation. Additionally, an excessively low HRT will cause the pressure in the runner to rise, increasing additional pumping energy consumption and being detrimental to the long-term stable operation of the system. In brief, the optimal HRT was determined to be 1.5 min after considering factors such as removal efficiency, ion selectivity, operating energy consumption, and system stability. 

### _3.2. The influence of discharge voltage on the selectivity of ammonia towards sodium_ 

The hydration radius of NH4+ (3.31 Å) is slightly smaller than that of Na<sup>+</sup> (3.58 Å), and the hydration energy of NH+4 (~300 kJ/mol) is significantly lower than that of Na<sup>+</sup> (~405 kJ/mol) [11,18,33], resulting in a lower energy barrier and smaller steric resistance when NH+4 dehydrated into the membrane phase and transported within the membrane pores [12,33]. Therefore, an optimal voltage difference is needed to maintain the alkaline environment, to minimize the loss of ammonia nitrogen and return as many monovalent ions (such as Na<sup>+</sup> ) as possible from the concentration chamber to the feed-water chamber, thereby improving the purity of ammonia nitrogen. The results show that the discharge voltage of 0.2 V not only maintains a high retention rate of ammonia nitrogen, but also has a high Na<sup>+</sup> migration rate after 

the discharge (Fig. 5a and b). On the one hand, although the ammonia nitrogen is well retained at 0.1 V discharge voltage (Fig. 5a), the ASMR value of NH4+ is low (Fig. 5c), which is due to the weak electrostatic repulsion and a slight decrease in pH (Fig. S2); However, due to the weak electrical repulsion, the ASMR value of Na<sup>+</sup> is also low, indicating undesirable selectivity. On the other hand, an excessively high discharge voltage (0.3 V) resulted in a more significant decrease in pH (Fig. S2), which facilitated the conversion of NH3(aq) to NH+4 . At the same time, the strong electrostatic repulsion effect (consistent with the higher ASMR value of NH4+ at 0.3 V discharge voltage as shown in Fig. 5c) led to a significant loss of ammonia nitrogen in the concentration chamber (Fig. 5a). In addition, as the discharge voltage increases, the energy consumption also increases (Fig. 5d). Therefore, 0.2 V is chosen as the optimal discharge voltage, which not only avoids the retention of a large amount of Na<sup>+</sup> due to weak electrostatic repulsion at 0.1 V, but also avoids the loss of ammonia nitrogen caused by a severe pH drop at 0.3 V. 

### _3.3. Continuously production of ammonia-rich solution using synthetic dilute wastewater_ 

Under the optimal operating conditions (carbon content of 5 wt%, voltage of 2.0 V, HRT of 1.5 min), the continuous treatment capacity of FCDI for simulated urban wastewater (including 1000 mg/L NaCl, 100 mg/L CaCl2 and ~ 43 mg/L NH4+-N) was systematically investigated. As shown in Fig. 6a, b, the ion concentrations in the effluent remained stable after continuous operation for 12 h, while the concentrations of NH4+-N (including NH3-N) and Na+ in the concentration chamber showed a near-linear upward trend, indicating that they could be effectively transferred to the concentration chamber through MCEM. However, Ca<sup>2+</sup> was highly intercepted by MCEM and was barely detected in the concentration chamber. The Ca<sup>2+</sup> concentration in the effluent remained at the initial level (Fig. 6c). The selective blocking of multivalent cations (such as Ca<sup>2+</sup> ) by MCEM significantly reduced the risk of Ca(OH)2 fouling and improved the selectivity of the migration of 



<!-- Start of picture text -->
a. ~ TotalofN L_JNH,N ll NH,-WI a b”<br>:. wiaEw<br>z : 3 60<br>i . rT 4oz = oa<br>= wei<br>i<br>04 02 ”<br>os 02<br>ans go vonage Discharge voltage (V)<br>«. d-<br>z<br>_1s 2<br>:<br>Ea<br>a. ”<br>E<br>S06: 5»5<br>z<br>2<br>0.0 of 02 03 "e°; “ a<br>Discharge voltage (V) Discharge voltage (V)<br><!-- End of picture text -->

**Fig. 5.** (a) comparison of ASMR at different discharge voltages; (b) the effects of discharge voltage on the ammonia and Na<sup>+</sup> recovery; (c) comparison of the average migration rates of NH4+ and Na+ under different discharge voltages; (d) comparison of energy consumption at different discharge voltages during discharging process. Experiment conditions: carbon content = 5 wt%; charge voltage = 2.0 V; charge time = 12 h; HRT = 1.5 min, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, Feed-water concentration = 1000 mg/L NaCl, 100 mg/L CaCl2, 43 mg/L NH+4 -N. The experimental results are all evaluated for errors through three parallel repeated experiments. 

7

<!-- page 8 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 



<!-- Start of picture text -->
Ayooo [Concentration chamber N Di2s00 [= — Concentration chamber Na<br>700 Fo effluent N Effluent Na<br>® soo 200<br>Z 600 5 1500<br>z E<br>2 we 1000<br>&z<br>Z200 SS SO0F __..ot!. influent Naconcentration"yy<br>x Influent N concentration i<br>0400 200 300 400 500 600 700 800 © 400 200 300 400 500 600 700 600<br>Time (min) Time (min)<br>c Tnfluent G d*<br>12<br>_ 9 "<br>3<br>E © ~.—concentration chamberCa 10<br>== _ | -o-ffluentca z<br>2= 0 a9<br>20 8<br>7<br>o<br>© 100 200 300 400 500 600 700 600 *'o 100” 200” 300” 400 500 600700800<br>Time (min) Time (min)<br><!-- End of picture text -->

**Fig. 6.** Temporal variation of the concentrations of (a) NH4+-N (and NH3-N), (b) Na+, (c) Ca2+ in the concentration chamber and the effluent during the long-term continuous recovery of ammonia nitrogen in the SCSC system. (d) the pH of the concentration chamber changes over time. Experimental conditions: HRT = 1.5 min; charging voltage = 2.0 V; discharging voltage = 0.2 V; carbon content = 5 wt%; charging time = 12 h, discharging time = 2 h, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, Feed-water concentration = 1000 mg/L NaCl, 100 mg/L CaCl2, 43 mg/L NH+4 -N. The experimental results were all evaluated for errors through three parallel repeated experiments, and the shaded areas in the figure represent the dynamic changes during the discharge stage. 

monovalent cations. After 12 h of enrichment, the concentrations of NH4+-N (including NH3-N) and Na+ in the concentration chamber reached 1006.7 mg/L and 2342.8 mg/L respectively (the average ammonium recovery rate was 83.89 mg/L per hour), and the corresponding concentration multiples were ~ 23 times and ~ 2.34 times. The obtained ammonia-rich solution has clear agricultural and industrial application value: ammonia is usually diluted below 1000 mg/L to prevent crop burn before agricultural application, so this product can be directly diluted and applied without further concentration. If it is necessary to prepare industrial-grade high-concentration ammonia (e. g., 15–25 wt%), this product can be used as an efficient feed for alkalifree or low- alkali distillation devices, significantly reducing the energy consumption of subsequent thermal concentration. Subsequently, after discharging at 0.2 V for 2 h, Na<sup>+</sup> and unprotonated NH4+ migrated back to the feed-water chamber, and finally the concentration chamber obtained an ammonia-rich solution of 753.3 mg/L NH3-N (containing NH4+-N) and 84.78 mg/L Na+. The ammonia purity in the process was ~90%, the average energy consumption was 14.86 kWh/kg N, and the water recovery rate was ~81%. The Ph in the concentration chamber pH continuously rose during the charging phase, indicating that OH<sup>−</sup> from Faraday reactions such as cathode ORR migrated in and promoted the conversion of NH4+ to NH3 solution. The pH still slightly elevated during the discharge phase, mainly due to the return of residual NH+4 to the feed-water chamber (Fig. 6d). The improved four-chamber FCDI cell in this study can directly obtain a high-purity ammonia-rich solution after discharge, without the need for solid-liquid separation. This greatly simplified the operation process and improved the process economy, laying a good foundation for its practical application. 

The stability test confirmed the potential application value of the system for ammonia nitrogen recovery and ammonia production in wastewater, but the 12 h operation time was still insufficient for practical application. During long-term operation, the following attenuation mechanisms may be encountered: i) Trace organic substances or colloids 

in the water body adsorbed on the membrane surface, increasing membrane resistance and hindering the transmembrane ion transport; ii) In the flow electrode, carbon particles underwent severe agglomeration due to long-term cycling, reducing the effective specific surface area and electrical conductivity, and increasing the risk of flow channel blockage. iii) The by-product H2O2 from the oxygen reduction reaction caused slow oxidation of the membrane and carbon materials, thereby weakening the separation performance. iv) The accumulation of ions in the concentration chamber leads to local supersaturation. Especially during the discharge stage with pH fluctuations, the reverse migration of SO24− /OH− and the residual Ca<sup>2+</sup> /Mg<sup>2+</sup> formed micro-scale deposits such as CaSO4/Mg(OH)2, thereby increasing the risk of membrane fouling. 

### _3.4. Ammonia-rich recovery from real domestic wastewater_ 

To validate the alkaline AEM/MCEM-coupled improved FCDI unit for real wastewater, the recovery of ammonia nitrogen from real domestic wastewater was evaluated. The performance of the FCDI system was tested to assess its potential in treating low concentration NH+4 -N domestic wastewater (the effluent from real wastewater treatment plants). In batch-mode, after charging at a constant voltage of 2.0 V for 90 min, the ion concentration and conductivity in the feedwater chamber decreased significantly (Table S1, Fig. 7a), indicating that the target ions successfully migrated and enriched in the concentration chamber. Additionally, the concentrations of polyvalent cations such as Ca<sup>2+</sup> and Mg<sup>2+</sup> remained basically unchanged, confirming that MCEM can effectively block their transmembrane migration, improve the selectivity of monovalent cations, and avoid membrane pollution caused by precipitates such as Ca(OH)2/Mg(OH)2. During the charging phase, ~69% of the cations (including NH4+-N, Na+, K+, Ca2+ and Mg2+) and ~ 46% of the total organic carbon (TOC) (Fig. 7b) were removed. Subsequently, after discharge at 0.2 V for 30 min, most of the Na<sup>+</sup> , K<sup>+</sup> and a 

8

<!-- page 9 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 



<!-- Start of picture text -->
Asoo —O-NHA-N7, (and NH,-N) p"™100 [charsing: Feed-waterto concentration<br>2Beamt \ —O-—-€,8Na’ 7> |e"3|p<br>5 3<br>=E= 150 ~N—$__ 5== «0<br>§ 100 NN $<br>e5~ —= 2 2<br>850 \ 5<br>ar 20 40 60 80 100 120 ° N Na K Ca Mg Toc<br>c= 100 Discharging: ConcentrationTime (min)to feed-water d.. ‘Samples<br>><br>32 80 a<br>5<br>> 10<br>$3<br>8 =z<br>3 40 a 9<br>é<br>2 2 8<br>$<br>3S 7<br>Zo<br>= N Na K 0 20 40 «60 «80 100 120<br>‘Samples Time (min)<br><!-- End of picture text -->

**Fig. 7.** Variations of (a) the concentration of major ions in the feed-water chamber, (b) ion removal efficiency, (c) recovery efficiency of NH+4 , Na+ and K+ during the discharge process, and (d) pH of the solution in the concentration chamber during the treatment of real municipal domestic sewage. Experimental conditions: charging voltage = 2.0 V; discharging voltage = 0.2 V; HRT = 1.5 min; carbon content = 5 wt%; charging time = 90 min; discharging time = 30 min, Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4. The shaded parts in (a) and (d) represent the changes in the discharge process. 



<!-- Start of picture text -->
2= gop natTaal concentraton=2a16men__—]concentration = 241.64 py 60 tel concentration= 260 mat<br>2 50 oan eerreecernereneeeneeenetneeences<br>3 200 Y Y“ v= +<br>= t60 Y e |« Y 3,<br>Zz 7 e i) Y<br>z 120 é B°°P y Feed.water chamber Na<br>> vy = © Concentration chamber Na<br>Z 20 é ign ,¢<br>7 vlz x é<br>2 0 . 10 .?<br>=xZz oe y© ConcentrationFeed-water chamberchamberN N oF @ é<br>0 20 40 60 80 100 ry 20 40 60 80 400<br>Charging time (min) Charging time (min)<br>cz10 opal7 concentration = 1069™mgR | d**<br>’ . 20<br>8 y ¥ .<br>z, pts<br>o=2 gl y© Feed-waterConcentrationchamberchamberK  k >B143 10<br>< 2 e- o? B<br>. e “ os.<br>0e<br>0 20 40 60 80 100 «0.0<br>Charging time (min) NINa NK Ni(Na+k)<br><!-- End of picture text -->

**Fig. 8.** Temporal variations of (a) ammonia nitrogen, (b) Na<sup>+</sup> , and (c) K<sup>+</sup> in the feed-water chamber and concentration chamber in the process of generating ammonia-rich solution from the coal gasification gray water; (d) Ammonia nitrogen selectivity. Experimental conditions: charging voltage = 2.0 V; HRT = 1.5 min; carbon content = 5 wt%; Flow-electrode volume = 100 mL, Flow-electrode electrolyte = 1 g/L Na2SO4, charging time = 90 min; discharging voltage = 0.2 V; discharging time = 30 min. The experimental results were evaluated by three parallel repeated experiments. 

9

<!-- page 10 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al._ 

small amount of unprotonated NH+4 in the concentration chamber migrated to the feed-water chamber, which further improved the purity of the NH3 (aq) in the concentration chamber. After the discharge, about 11.05%, 82.11%, and 85.98% of NH4+-N, Na+ and K+, respectively, returned from the concentration chamber to the feed-water chamber (Fig. 7a), obtained that the resulting concentrate was a high-purity product mainly consisting of ammonia (Fig. 7c). The pH of the concentration chamber continued to rise during the charging phase, confirming the formation of NH3, while during the discharge phase, the pH continued to increase, reflecting the further improvement of ammonia purity (Fig. 7d). The average energy consumption of ammonia nitrogen recovery and production of ammonia-rich solution was 11.62 kWh/kg N, and the final purity of ammonia-rich solution was ~78%. The above results showed that the four-chamber FCDI unit based on MCEM had good application potential in treating real wastewater containing lowconcentration ammonium. 

### _3.5. Ammonia recovery from high-strength wastewater_ 

To evaluate the potential of an improved four-chamber FCDI cell for treating high-concentration ammonia‑nitrogen wastewater, this study utilized simulated coal gasification gray water (prepared according to the method of Chen et al.) [11] as the research object, and investigated the feasibility of ammonia‑nitrogen recovery and the production of ammonia-rich solutions. The synthesized coal gasification gray water mainly contained ~241.64 mg/L NH4+-N, ~52.60 mg/L Na+, ~10.63 mg/L K<sup>+</sup> , 353.53 mg/L Ca<sup>2+</sup> , 12.89 mg/L Mg<sup>2+</sup> and 2.53 mg/L Fe<sup>3+</sup> . After 100 mL of feed solution was. 

introduced into the FCDI cells through batch-mode, the concentration of monovalent cations (such as NH+4 -N, Na+ and K+) in the feedwater chamber gradually decreased, while the concentration of corresponding ions in the concentration chamber increased almost linearly (Fig. 8a-c). This indicated that the monovalent cations successfully entered the concentration chamber from the feed-water chamber and were enriched. On the contrary, the concentrations of multivalent cations such as Ca<sup>2+</sup> , Mg<sup>2+</sup> , and Fe<sup>3+</sup> were basically unchanged in the feedwater chamber and were almost undetected in the concentration chamber (Fig. S3). This further proved that MCEM had an efficient retention effect on high-valence cations, thus significantly improving the electromigration selectivity of monovalent cations. After charging, about 72.2% NH+4 -N, 34.4% of Na+, and 32.6% of K+ were transformed from the feed-water chamber to the concentration chamber, resulting in a system energy consumption of 9.22 kWh/kg N. The selectivity of NH+4 - N for Na<sup>+</sup> , K<sup>+</sup> and (Na<sup>+</sup> + K<sup>+</sup> ) was 2.12, 2.22 and 1.08, respectively, indicating that the system had good enrichment capacity for ammonia nitrogen. Subsequently, after 30 min discharge of 0.2 V, about 87% of the Na<sup>+</sup> and 88% of the K<sup>+</sup> in the concentration chamber returned to the feed-water chamber, and ~ 12% of the unprotonated NH+4 also underwent reverse migration (Fig. S4). This further improved the purity of ammonia in the concentration chamber, and finally the purity of the ammonia-rich solution reached ~77%. 

In the treatment of low-concentration ammonia nitrogen wastewater, ~70% of the charge was used for the migration of Na<sup>+</sup> and K<sup>+</sup> , while less than 30% of the charge was directly used for NH4+-N recovery. This was mainly because the molar ratio of (Na<sup>+</sup> +K<sup>+</sup> )/NH+4 -N in such wastewater was usually high (~4.7). Under the action of electric fields, Na<sup>+</sup> and K<sup>+</sup> will compete with NH4+ for migration pathways under the action of electric fields, resulting in higher energy consumption for NH+4 - N removal. In contrast, when treating high-concentration ammonia nitrogen wastewater (e.g., coal gasification gray water), NH+4 -N, as the main cation (NH+4 -N/(Na++K+) molar ratio ~ 6.7), consumed ~65% of the charge (Fig. 8d). Compared with the treatment of low-concentration wastewater, the unit of ammonia nitrogen recovery energy consumption decreased by ~35%. The system showed a high ammonia nitrogen recovery efficiency and effective retention of polyvalent cations in both low and high concentration systems, indicating that the four-chamber 

FCDI unit based on MCEM had a wide range of treatment efficiency. 

### _3.6. Comparison with alternative methods_ 

Table 1 provided a comprehensive comparison of the performance of FCDI with other mainstream ammonia nitrogen removal/recovery technologies. For example, air stripping required the addition of alkali agents and the production of low-value ammonium salts, and there were problems of exhaust gas emissions and scaling in stripping towers, which were more suitable for high-concentration ammonia nitrogen wastewater [11,14,20]. Reverse osmosis could achieve ammonia nitrogen concentration, but the energy consumption was high and the monovalent cation was generally retained, limiting the purity of the product [9,14]. The forward osmosis has low energy consumption and can recover ammonia nitrogen, but its reverse salt flux (i.e., the flux that caused the extraction solution to be lost) still restricted its long-term operation [14]. Membrane distillation and membrane contactors relied on hydrophobic membrane for ammonia recovery, usually requiring the addition of alkali to convert it into ammonium salts, and they faced the risks of membrane wetting and scaling [14,19]. The ion exchange and adsorption methods are simple to operate, but they are significantly affected by competing ions (e.g., Na<sup>+</sup> , Ca<sup>2+</sup> , Mg<sup>2+</sup> , etc.), and the chemical or energy costs of the regeneration process are high [2,5,13]. Although the chemical methods represented by struvite precipitation can recover nitrogen and phosphorus at the same time, it is difficult to compete with natural minerals due to their high costs and limited economic value of the product [2,11,12,18,21,22]. The biological methods mainly include the activated sludge and new denitrification processes (such as partial nitrification-anammox, denitrification, photosynthetic bacteria, microalgae, etc.) [9,11,17,23,38,39]. Among them, the denitrification process converts ammonia nitrogen to N2 which is not in line with the concept of resource recycling and increases the implied cost of nitrogen recovery [11,42]. Although anaerobic ammonia oxidation is energy-saving, it has a long start-up period and is sensitive to environmental fluctuations, so it is mainly suitable for high‑nitrogen wastewater [14]. 

Electrochemical techniques (e.g., electrodialysis, microbial fuel cells, microbial electrolytic cells, and microbial desalination tanks) have been widely used for removing NH4+-N from wastewater and recovering ammonia [7,16,17,24,29,30,40]. This method usually relies on an electric field to drive the migration of NH+4 to the cathode region, uses self-rising pH environment at the cathode to promote the formation of NH3, and is coupled with subsequent ammonia separation units (e.g., air blow-off system, acid absorption, etc.) to achieve the selective recovery of ammonia [6,10,11,18]. Among them, microbial electrochemical systems can synchronously oxidize organic matter to remove TOC and recover ammonia nitrogen, so it is considered a potential technology for ammonia nitrogen treatment and resource utilization [2,5–7,11] However, these methods often rely on the application of energy (e.g., aeration) or chemical reagents (e.g., H2SO₄, HCl) to achieve the separation and capture of ammonia, increasing operational costs and operational complexity [9,12]. Although the CDI technology has the advantages of simple operation and low cost, its static electrode leads to discontinuous ammonia nitrogen removal, limited adaptability to highconcentration wastewater, and difficulty in large-scale application, limiting its popularization in actual wastewater treatment [11,13,18]. In contrast, the FCDI technology is more suitable for the removal and recovery of ammonia nitrogen wastewater at different concentrations due to its continuous operation characteristics and adaptability to concentration fluctuations [10,11,18]. However, FCDI still faces the problem of high energy consumption. Although progress has been made in reducing energy consumption through process improvements in recent years, for instance, the CapAmm process can reduce the energy consumption of ammonia recovery from synthetic urine to 7.8 kWh/kg N, the product is low value-added (NH4)2SO4 and requires additional acid reagents [18] Zhang et al. [10] used the pH-dependent NH+4 /NH3 equilibrium to 

10

<!-- page 11 -->
_Q. Liu et al.                                                                                                                                                                                                                                      Chemical Engineering Journal_ 

_Chemical Engineering Journal 540 (2026) 177629_ 

**Table 1** 

Comparison of the performance of different techniques in removing and recovering ammonia nitrogen from wastewater. 

|Methods|Wastewater type|NH4<br>+-N<br>concentration<br>(mg/L)|Recovery form|NH4<br>+-N removal/<br>recovery efficiency<br>(%)|Remarks|Ref|
|---|---|---|---|---|---|---|
|Reverse osmosis|Real wastewater|127|Ammonium|87|40–120 kWh/kg N|[14]|
|Forward osmosis|Real urine|132.8|Urea/NH4Cl|50|Membrane Fouling|[15]|
|Membrane distillation|Synthetic shale Gas<br>wastewater|186.7|NH4H2PO4|75|Additional of acid|[19]|
|Air stripping|Synthetic swine manure<br>wastewater<br>i|~1444|(NH4)2SO4|86|Additional of acid|[20]|
|Struvite precipitation|Landfill leachate|~600|Struvite|73|Additional of acid|[21]|
|Precipitation+ gas-|Anaerobically Digested|2300|Struvite and NH3|92–93|Recovery of N and P|[22]|
|permeable membranes|swine wastewater||||(addition of MgCl2)||
|Photosynthetic bacteria|Livestock breeding<br>wastewater<br>i|4431.4|Bacteria products|71.1|Recovery of N and TOC|[38]|
|Microalgae|Landfill leachate|410.3|Algae products|90.7|Recovery of N and P|[39]|
|dual-bacteria bioreactor|i<br>Synthetic wastewater|20|N2|91.3|Recovery of N and Cr|[23]|
|Electrocatalysis|Synthetic wastewater|50|N2|~100|Recovery of N2and Cl2|[16]|
|Microbial fuel cell+air|Synthetic urine|600|NH4SO4NH4HB4O7|11.4|Recovery of Ammonium|[17]|
|stripping|||||and produce energy||
|Electrochemical<br>membranes+air|Synthetic wastewater|60|NH3|88|2.12 kWh/kg N|[24]|
|stripping|||||||
|CDI|Synthetic wastewater|200|Ammonium|~58|0.8 kWh/kg N|[29]|
|CDI|Single NH4Cl|130.8|Ammonium|–|160.8 kJ/molNH4Cl|[40]|
|CDI|Single NH4Cl|130.8|Ammonium|–|126.1 kJ/molNH4Cl|[30]|
|FCDI|Single NH4Cl|140|Ammonium|73.9|2.02 kWh/kg N|[13]|
|ICC-FCDI|Synthetic Wastewater|10|Mixture|41.5± 1.3|24.1–31.7 kWh/kg N|[41]|
|SCC-FCDI|Synthetic wastewater|~43|Ammonia-rich solution (Further<br>separation)|45.3|38.5 kWh/kg N|[10]|
|Stracked FCDI|Synthetic wastewater|1400|(NH4)2SO4|–|17.6 kWh/kg N|[34]|
|CapAmm|Synthetic domestic|~43|(NH4)2SO4|66|24.8 kWh/kg N|[18]|
|SCC-MFCDI|Synthetic coal<br>i|~250|Ammonia-rich solution (Further|42|17.1 kWh/kg N|[11]|
||gasification gray water||separation) and N2||||
|ICC-M-FCDI|i<br>Synthetic domestic|~43|<br>Ammonia-rich|85.8|26.3 kWh/kg N|This|
|||||||study|
||Real domestic|~46.7|Ammonia-rich solution|75.6|11.62 kWh/kg N|This|
||wastewater|||||study|
||Synthetic coal<br>i|~241.6|Ammonia-rich solution|72.2|9.22 kWh/kg N|This|
||gasification gray water|||||study|



remove ammonia nitrogen and produce ammonia-rich solution through FCDI, but there were problems such as limited NH+4 removal rate and poor selectivity for polyvalent cations. Chen et al. [11] used highvoltage operation of FCDI to effectively remove ammonia nitrogen and inhibit the contamination of the membrane caused by Ca<sup>2+</sup> /Mg<sup>2+</sup> deposition. However, the resulting ammonia-rich solution was directly mixed with the flow electrode and required further separation, which increased the process and cost. Compared with the above studies, the FCDI system constructed in this work shows significant advantages in monovalent cation selectivity, membrane pollution control, and the production of high-purity ammonia-rich solutions with chemical-free substance, and avoids the mixing problem of products and electrode materials. The system shows good ammonia nitrogen removal and recovery performance for both low-concentration actual domestic sewage and high-concentration synthetic coal gasification gray water, and has outstanding technical competitiveness. 

### **4. Conclusions and outlook** 

In this study, a four-chamber FCDI technology constructed based on MCEM is proposed for the efficient recovery of ammonium nitrogen from wastewater and the direct production of high-purity ammonia solutions without the use of chemicals and additional energy input. The system adopts a four-chamber configuration, operating under the conditions of 2.0 V charge and 0.2 V discharge, and realizes the selective electromigration and enrichment of NH4+ by taking advantage of the difference in migration rates of NH+4 and other monovalent cations in the charge/discharge stage. The results show that the FCDI system is suitable for the resource recovery of wastewater with different ammonia 

nitrogen concentrations, and it has the following outstanding advantages: i) The introduction of MCEM greatly improves the migration selectivity of monovalent cations, and effectively inhibits the formation of Ca(OH)2 and Mg(OH)2 precipitates on the membrane surface, avoiding membrane pollution and ensuring long-term operation stability; ii) The system has high NH4+ removal efficiency, and the entire production process of the ammonia-rich solution does not rely on external chemical reagents, resulting in low overall energy consumption; iii) The independent concentration chamber design avoids the mixing of the ammonia-rich solution with the flow electrode, eliminating the need for subsequent separation steps, simplifies process, reducing operating costs, and preventing the adsorption loss of ammonia nitrogen by the carbon electrode; iv) The purity of the ammonia-rich solution obtained is significantly improved, reaching ~78% and ~ 77% in the treatment of actual domestic sewage and synthetic coal gasification gray water, respectively, which is better than the 70.4% reported in the literature [11]; v) The system also shows good synchronous removal ability of TOC in actual domestic sewage, expanding its application potential in complex real wastewater treatment. In addition, the stability of the system during the ammonia production phase can be further evaluated by monitoring the change in the pH of the solution during the operation process. In brief, the FCDI system developed in this study provides a promising technical route for the high-selectivity recovery and high-value resource utilization of ammonia nitrogen in wastewater. 

Although the MCEM-coupled four-chamber FCDI system developed in this study shows good potential in the selective removal of NH+4 -N and the production of ammonia-rich solutions, further optimization is still needed in terms of energy consumption reduction and long-term 

11

<!-- page 12 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al._ 

operational economy in practical industrial applications. Future research can focus on the following directions: 

### **Data availability** 

No data was used for the research described in the article. 

- i) Electrode material design and optimization: The electrode material, as the core component of FCDI, directly determines the energy efficiency of the system. At present, the widely used commercial activated carbon generally has problems such as insufficient conductivity, poor hydrophilicity and low ion selectivity, resulting in high energy consumption. The development of electrode materials with high conductivity, good hydrophilicity, and specific ion selectivity is a key way to reduce system energy consumption. 

- ii) MCEM performance enhancement: The introduction of MCEM improves selectivity but also increases the internal resistance and energy consumption of the system. By surface modification or the development of highly conductive MCEM, it is expected to reduce the membrane resistance, thereby reducing the overall cost investment. 

- iii) Long-term operation and scale-up verification: To achieve industrial-grade applications, it is necessary to conduct long-term stability tests using actual high-concentration wastewater (such as landfill leachate, urine, shale gas wastewater, petrochemical wastewater, etc.) and carry out large-scale reactor studies to evaluate their performance and durability under actual working conditions. 

- iv) System internal resistance and mass transfer optimization: In the current system, the limited conductivity of the graphite current collectors and the adhesion of carbon particles on the surface of the hose lead to an increase in internal resistance and a decrease in ion migration efficiency. By optimizing the runner structure, improving the electrode slurry circulation mode and the current collector design, the internal resistance of the system can be effectively reduced, and the mass transfer efficiency and energy efficiency can be improved. 

Through the above-mentioned innovation of electrode materials and membrane materials, as well as the comprehensive optimization of the system structure and operating conditions, it is expected to further promote the industrialization of this technology with low energy consumption, high stability and easy scale-up. 

### **CRediT authorship contribution statement** 

**Qilin Liu:** Writing – review & editing, Writing – original draft, Investigation, Data curation. **Yan Lei:** Methodology, Funding acquisition. **Xingtao Xu:** Supervision, Resources, Formal analysis. 

### **Declaration of competing interest** 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

### **Acknowledgements** 

This study was financially supported by the China Education Association for International Exchange: (From the Yangtze River to the Vistula River-Research on Rapid Electrochemical Detection of Antibiotics in Water Bodies 2022219). 

### **Appendix A. Supplementary data** 

Supplementary data to this article can be found online at https://doi. org/10.1016/j.cej.2026.177629. 

### **References** 

- [1] Q. Zhang, T.Q. Wei, M.F. Fei, X.J. Wang, N.N. Cao, H.W. Chi, H.Z. Zheng, X. Y. Zhao, N. Xu, J. Zhu, Solar-driven efficient and selective ammonia recovery from ammonium-containing wastewater, Nat. Sustainability 8 (2025) 1058–1067. 

- [2] B. Maqdasi, E. Alhseinat, J. Rodríguez, K. Al-Ali, Ammonia recovery from wastewater: A critical review of technologies with emphasis on capacitive deionization, Chem. Eng. J. Adv. 24 (2025) 100901. 

- [3] S.S. Chen, H.W. Hu, H.H. Zhao, G.J. Cui, G.S. Zhang, J.P. Zhang, Simulation and Economic Evaluation of the Ammonia Recovery Process Enhanced by Ionic Liquids, ACS Sustain. Chem. Eng. 13 (2025) 12242–12251. 

- [4] B.Q. Deng, J. Zhang, Z.Q. Zhang, J. Zhang, D.Q. Wei, P.Y. Xiang, S.Q. Xia, Needleshaped Fe nanorod self-supported cathode equipped in a stacked transmembrane electro-chemisorption system for efficient electrocatalytic nitrate reduction to ammonia with simultaneous ammonia recovery, Desalination 619 (2026) 119435. 

- [5] Z. Zhang, L. Jing, H. Wang, J.L. Li, L. Zhang, Nitrogen recovery and removal technologies for petrochemical wastewater: A comprehensive review of pretreatment, biological processes, and integrated physicochemical–biological processes, Chem. Eng. J. 525 (2025) 170217. 

- [6] Y.M. Yu, P. Perumal, T. Sithole, T. Luukkonen, Recovery of ammonium and nitrate from wastewater using adsorption-based techniques: a review, J. Clean. Prod. 519 (2025) 145976. 

- [7] D.J. Liu, J.X. Yuan, P.Y. Ren, L. Shi, Z.P. Zhu, C.Y. Zhang, H.M. Dong, D.Z. Liu, Electrochemical ammonia recovery from wastewater: the critical roles of electrode engineering toward scale-up, Water Res. 288 (2026) 124708. 

- [8] Y. Bi, M.J. Li, M.U. Farid, A.K. An, Machine learning-driven dynamic prediction and optimization for ammonia recovery in membrane distillation system, Water Res. 286 (2025) 124205. 

- [9] M. Farghali, Z.H. Chen, A.I. Osman, I.M. Ali, D. Hassan, I. Ihara, D.W. Rooney, P.S. Yap, Strategies for ammonia recovery from wastewater: a review, Environ. Chem. Lett. 22 (2024) 2699–2751. 

- [10] C.Y. Zhang, J.X. Ma, T.D. Waite, Ammonia-Rich Solution Production from Wastewaters Using Chemical-Free Flow-Electrode Capacitive Deionization, ACS Sustain. Chem. Eng. 7 (2019) 6480–6485. 

- [11] T.Q. Chen, L.Q. Xu, S. Wei, Z.Q. Fan, R.B. Qiao, X.L. Ren, G. Zhou, H.Q. Yang, J. Y. Wu, H.B. Chen, Ammonia-rich solution production from coal gasification gray water using Chemical-free Flow-Electrode capacitive deionization coupled with a monovalent cation exchange membrane, Chem. Eng. J. 433 (2022) 133780. 

- [12] R.J.N. Aka, E. Agyekum-Oduro, J. Zhu, S. Wu, Integrating electrolytic struvite precipitation with ammonia scrubbing toward complete recovery of nitrogen and phosphorus from anaerobic digestate of poultry litter, Sep. Purif. Technol. 370 (2025) 133287. 

- [13] C. Li, B.W. Liu, D.Z. Fang, P. Zhang, F.K. Li, X.Y. Qiu, X.P. Mo, K.X. Li, Polyanilinederived mesoporous carbon electrode for selective and efficient ammonium removal with in a flow-electrode capacitive deionization system, J. Environ. Chem. Eng. 11 (2023) 110857. 

- [14] H.Q. Chang, M.Z. Lu, Y.Y. Zhang, Z.W. Zhang, Z.W. Zhou, Y. Liang, R.D. Vidic, Consideration of Potential Technologies for Ammonia Removal and Recovery from Produced Water, Environ. Sci. Technol. 56 (2022) 3305–3308. 

- [15] F. Volpin, H.J. Heo, M.A.H. Johir, J. Cho, S. Phuntsho, H.K. Shaon, Technoeconomic feasibility of recovering phosphorus, nitrogen and water from dilute human urine via forward osmosis, Water Res. 150 (2019) 47e55. 

- [16] L. Tian, X.Y. Xia, L.J. Zhou, L.L. Zheng, Q.J. Xing, L.S. Zhang, J.P. Zou, Z.Q. Liu, Enhanced chlorine enrichment via electron-deficient centers of Co(III) for efficient electrochlorination and ammonia removal, Appl. Catal. B Environ. 340 (2024) 123260. 

- [17] P. Kuntke, K.M. Smiech, H. Bruning, G. Zeeman, M. Saakes, T.H.J.A. Sleutels, H.V. M. Hamelers, C.J.N. Buisman, Ammonium recovery and energy production from urine by a microbial fuel cell, Water Res. 46 (2012) 2627–2636. 

- [18] C.Y. Zhang, J.X. Ma, J.K. Song, C. He, T.D. Waite, Continuous Ammonia Recovery from Wastewaters Using an Integrated Capacitive Flow Electrode Membrane Stripping System, Environ. Sci. Technol. 52 (2018) 14275–14285. 

- [19] Z.R. Ma, H.Q. Chang, D. Qu, Z.S. Yan, F.S. Qu, Simultaneous recovery of fresh water and ammonia from produced water by membrane contactor coupled with membrane distillation, Water Res. 288 (2026) 124667. 

- [20] H.R. Zhang, A. Alengebawy, Y.H. Yang, Z. Shi, M. Samer, Y.Z. Zhu, P. Ai, Electrolyte-free electrochemical ammonia stripping integrated with flocculation for efficient nitrogen recovery from swine manure biogas slurry, Bioresour. Technol. 440 (2026) 133440. 

- [21] W.A. Fadilah, W. Abdulkadur, R.C. Omar, M.H.Z.M. Harum, A.L. Ahmad, Innovative two-stage membrane distillation: A breakthrough in ammonia removal and recovery, Desalination 615 (2025) 119225. 

- [22] M.B. Vanotti, P.J. Dube, A.A. Szogi, M.C. García-Gonzalez, Recovery of ammonia and phosphate minerals from swine wastewater using gas-permeable membranes, Water Res. 112 (2017) 137e146. 

- [23] Y. Wang, Y.H. Bai, L. Xu, J.F. Su, J.T. Feng, Y. Zhang, W.J. Chen, J.T. Bai, Mechanistic insights and performance of Mn redox cycling in a dual-bacteria bioreactor for ammonium and Cr(VI) removal, Water Res. 281 (2025) 123713. 

12

<!-- page 13 -->
_Chemical Engineering Journal 540 (2026) 177629_ 

_Q. Liu et al._ 

- [24] S.Y. Qi, W. Zhang, G.Z. Ramon, A. Ronen, Sustainable ammonia recovery in electrochemical membranes: The critical role of electromigration, J. Membr. Sci. 726 (2025) 124018. 

- [25] J.Y. Peng, X.R. Zhao, Y.X. Huang, C.J. Zhao, M.J. Shi, Electron-Delocalized Benzimidazole-Linked Organic Electrode with Enhanced Redox Availability for High-Performance Ammonium Capture via Capacitive Deionization, Adv. Funct. Mater. 35 (2025) 2506369. 

- [26] X.T. Kong, C.Y. Zhang, C.H. Hou, T.D. Waite, J.X. Ma, Fouling in capacitive deionization: A critical review, Environ. Sci. Technol. 59 (2025) 13566–13584. 

- [27] C.Y. Wang, Y.B. Qiu, C. Wang, Y.B. Xu, L.F. Ren, J.H. Shao, Efficient groundwater defluorination over a wide concentration gradient through capacitive deionization with a three-layer structured membrane coating electrode, J. Hazard. Mater. 462 (2024) 132703. 

- [28] H. Wang, Y. Zhu, Y. Liu, Y.Q. Li, X.T. Xu, X.J. Liu, H.Y. Zhao, L.K. Pan, Challenges and design strategies of metal sulfides for superior-performance capacitive deionization, Nano Energy 142 (2025) 111175. 

- [29] L.W. Miao, M. Gao, R. Li, K. Li, W.L. Xiao, R.C. Li, T.Q. Ao, Y.J. Ling, H.Y. Mou, W. Q. Chen, “One stone, two birds”: A one-step sustainable dual-salt template route to synthesize glucose-derived porous carbon towards ammonium ion removal via capacitive deionization, Desalination 614 (2025) 119212. 

- [30] S.Y. Wang, Z.H. Pan, Z. Li, H.H. Zhuang, L. Zhao, Z.L. Li, Y.H. Lei, G. Wang, CNT/ copper hexacyanoferrate: A superior Faradic electrode for ammonium ion removal with stable performance and high capacity, Chem. Eng. J. 466 (2023) 143163. 

- [31] H.M. Sun, P.Y. Wang, X.D. Zhang, B. Wu, M.H. Cui, H.B. Liu, M.E. Ersahin, H. Ozgun, H. Liu, Flow-electrode capacitive deionization for enhanced selective separation of ammonia, phosphorus, and caproate from sewage sludge fermentation: Performance and mechanistic insights, Bioresour. Technol. 419 (2025) 132048. 

- [32] F. Yu, X.C. Zhang, Z.Q. Yang, P.Y. Yang, L.Q. Li, J. Wang, M.T. Shi, J. Ma, Carbon aerogel electrode for excellent dephosphorization via flow capacitive deionization, Desalination 528 (2022) 115614. 

- [33] Q.L. Liu, Y. Lei, X.T. Xu, S.H. Bi, X.C. Xiao, Nitrogen/oxygen-codoped carbon aerogel electrode for excellent deammoniation performance using a flow-electrode capacitive deionization, Desalination 600 (2025) 118531. 

- [34] K. Fang, W.Y. He, F. Peng, K.J. Wang, Ammonia recovery from concentrated solution by designing novel stacked FCDI cell, Sep. Purif. Technol. 250 (2020) 117066. 

- [35] A. Alkhaldi, A. Alsultan, K. Alsaikhan, R.X. Xie, J.H. Li, Z.M. Peng, Removal and Recovery of Ammonium and Phosphate from Wastewater Using a Redox Flow Deionization Cell (RFDC), ACS EST Water 3 (2023) 1182–1191. 

- [36] T.Q. Chen, S. Wei, L.Q. Xu, X.C. Tang, H.B. Chen, Simultaneous water softening and selective ammonia nitrogen recovery from coal gasification gray water using an innovative four-chamber flow-electrode electrochemistry system, Desalination 576 (2024) 117361. 

- [37] A. Rommerskirchen, B. Ohs, K.A. Hepp, R. Femmer, M. Wessling, Modeling continuous flow-electrode capacitive deionization processes with ion-exchange membranes, J. Membr. Sci. 546 (2018) 188–196. 

- [38] A.Q. Yang, M. Peng, G.M. Zhang, F. Meng, Y. Zhang, Z.G. Zou, Effects of lightoxygen conditions on microbial community of photosynthetic bacteria during treating high-ammonia wastewater, Process Biochem. 72 (2018) 137–142. 

- [39] A. Paskuliakova, S. Tonry, N. Touzet, Phycoremediation of landfill leachate with chlorophytes: phosphate a limiting factor on ammonia nitrogen removal, Water Res. 99 (2016) 180e187. 

- [40] S.Y. Wang, L. Zhao, Y.H. Lei, Z. Li, G. Wang, N-doped MnO2 with abundant oxygen vacancies achieves high-capacity and stable ammonium ion capture by capacitive deionization, Sep. Purif. Technol. 329 (2024) 125204. 

- [41] Y.H. Bian, X. Chen, L. Lu, P. Liang, Z.Y. Ren, Concurrent Nitrogen and Phosphorus Recovery Using Flow-Electrode Capacitive Deionization, ACS Sustain. Chem. Eng. 7 (2019) 7844–7850. 

- [42] S.X. Xiang, Y.H. Liu, G.M. Zhang, R. Ruan, X.D. Wu, H.L. Zheng, Q. Zhang, L. P. Cao, New progress of ammonia recovery during ammonia nitrogen removal from various wastewaters, World J. Microbiol. Biotechnol. 36 (2020) 144. 

13
