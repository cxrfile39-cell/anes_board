# 內容來源檔（上半）：每一條 = (文字, "來源代號 來源代號")；純數字為 PMID，W_ 開頭為網頁
# 多句條目逐句標示：來源以 | 分組，組數須等於句數；整條只有一筆來源時不必重複寫。
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("upd", "近兩年指引更新 Guideline & consensus update", "2024-12 to 2026-12 · guidelines, consensus statements and society recommendations only", [
 ("Read first: what changed", [
  T(["Topic", "2025–2026 update"], [
    ["Adult fasting", "2026 international consensus: solids ≥6 h (≥8 h after a large fatty meal); clear liquids encouraged until 2 h, and institutions may allow clear liquids <2 h; gum or lollipops allowed until transfer"],
    ["GLP-1 RA / GIP agonists", "2025 multidisciplinary consensus: continue before elective surgery; individual aspiration-risk assessment and mitigation"],
    ["SGLT2 inhibitors", "Omit the day before and the day of the procedure (2025 consensus); 2026 SPAQI: tailor to diabetes status and comorbidity, monitor for euglycaemic DKA"],
    ["Unanticipated difficult intubation", "DAS 2025: linear Plan A–D algorithm retained; continuous oxygen delivery, first-attempt success, waveform capnography"],
    ["Neuraxial and deep blocks on antithrombotics", "ASRA 5th edition: 'low dose / high dose' replaces 'prophylactic / therapeutic'; interruption individualised by renal function; drug-level testing added"],
    ["Regional analgesia", "ASA 2026: strong recommendation for fascial plane blocks after open cardiothoracic, abdominal and pelvic surgery and mastectomy"],
    ["ICU sedation", "SCCM 2025 focused update: dexmedetomidine over propofol, melatonin, enhanced mobilisation (all conditional)"],
    ["Breastfeeding after anaesthesia", "AAGBI 2026: 'sleep and keep' — discarding breast milk is not necessary"],
    ["Caesarean delivery ERAS", "ERAS Society 2026 update in three parts (antenatal/preoperative, intraoperative, postoperative)"]],
    "41657234 39781571 42067493 41203471 39880411 W_esra5 41363869 39982143 41532178 40335350 40335352 40335351", "Details in each chapter"),
 ]),
 ("Newly published guideline versions (2025–2026)", [
  ("Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting (executive summary, Anesth Analg 2026): risk identification, baseline risk reduction, prophylaxis with 2 interventions in adults at any risk, rescue with a different drug class, paediatric PONV, implementation, and antiemetics as ERAS elements.", "41237407 W_ponv5"),
  ("Surviving Sepsis Campaign 2026 international guidelines for adults, published together with a paediatric guideline. Adult changes include an initial MAP of 60–65 mm Hg in septic shock at age ≥65 years, either invasive or noninvasive blood pressure monitoring, corticosteroids for all septic shock, and prehospital antimicrobials when in-hospital evaluation is >60 min away.", "41869847 41869844 | 42272214"),
  ("European Malignant Hyperthermia Group: updated 2024 guideline on recognition and management of an MH crisis. Key numbers: dantrolene 2–2.5 mg/kg IV repeated every 10 min, hyperventilation at 2–3 times normal minute volume with 100% O2, and monitoring for at least 24 h.", "39482150 | W_emhg24"),
  ("2024 EACTS/EACTAIC guidelines on patient blood management in adult cardiac surgery (with EBCP), published in several journals. It adds a new section on postoperative management and also covers short- and long-term mechanical circulatory support and organising an institutional PBM programme.", "40410063 39385500 | 39385500"),
 ]),
])

chap("gen", "一般麻醉 General anaesthesiology", "Preoperative assessment, airway, neuromuscular block, PONV, malignant hyperthermia, safety", [
 ("Preoperative cardiovascular and medication management", [
  ("The 2024 AHA/ACC multisociety guideline on perioperative cardiovascular management for noncardiac surgery supersedes the 2014 ACC/AHA guideline.", "39316661"),
  ("CHEST 2022 antithrombotic guideline: 44 recommendations, of which only two are strong — against heparin bridging in atrial fibrillation, and continuing VKA for pacemaker or ICD implantation.", "35964704"),
  ("Diabetes (AAGBI-led consensus 2026): individualised care plans, clinical judgement on proceeding with out-of-range HbA1c, correct insulin prescribing, and capillary glucose and ketone monitoring.", "41696887"),
  ("GLP-1 RA and dual GIP/GLP-1 agonists: continue before surgery, complete an individual aspiration-risk assessment, and use techniques that mitigate aspiration risk during sedation or general anaesthesia.", "39781571"),
  ("Upper gastrointestinal symptoms alone should not be used to judge gastric content. Consider regional anaesthesia as the primary technique and point-of-care gastric ultrasound before induction, if appropriate.", "39781571"),
  ("SGLT2 inhibitors: omit on the day before and the day of the procedure; the main risk is euglycaemic ketoacidosis with glucose <11.0 mmol/L (200 mg/dL).", "39781571"),
  ("The FDA advises stopping SGLT2 inhibitors 3–4 days before surgery regardless of diabetes; SPAQI 2026 instead tailors management to diabetes status, comorbidity and periprocedural diet.", "42067493"),
 ]),
 ("Adult fasting (2026 international consensus)", [
  ("Solids: fast ≥6 h before anaesthesia or sedation; ≥8 h may be needed after a large, fatty meal.", "41657234"),
  ("Non-clear liquids (milk, milk products, meal-replacement drinks, enteral feeds): 6 h. Tea or coffee with a small amount of milk (up to one-fifth of the volume) counts as a clear liquid.", "41657234"),
  ("Clear liquids should be taken until 2 h before anaesthesia; institutions may adopt protocols allowing clear liquids <2 h, and should actively minimise prolonged clear-liquid fasting.", "41657234"),
  ("Gastric ultrasound by a trained provider may guide decisions when more information is needed. Chewing gum and lollipops may be used until transfer, and oral intake should resume as soon as clinically feasible.", "41657234"),
 ]),
 ("Airway management", [
  ("The 2022 ASA difficult airway guidelines were developed jointly with international societies including ESAIC, the European Airway Management Society and the Society for Pediatric Anesthesia.", "34762729"),
  ("DAS 2025 (unanticipated difficult intubation in adults): 65 recommendations covering assessment and planning, peroxygenation, RSI, the physiologically difficult airway, obesity, human factors and point-of-care ultrasound.", "41203471"),
  ("DAS 2025 keeps the linear algorithm: tracheal intubation (Plan A), supraglottic airway (Plan B), facemask ventilation (Plan C), emergency front-of-neck airway (Plan D). Priorities: continuous oxygen delivery, first-attempt success, and confirmation of ventilation with waveform capnography.", "41203471"),
  ("Obesity (SOBA 2025): pre-oxygenate ramped ≥30° head-up with high FiO2, consider high-flow nasal oxygen, intubate on the operating table, and use a videolaryngoscope first-line.", "40468902"),
  ("Before extubating a patient with obesity: pre-oxygenate head-up and confirm reversal of neuromuscular block with quantitative monitoring.", "40468902"),
 ]),
 ("Neuromuscular block (ESAIC 2023, ASA 2023)", [
  ("Use a muscle relaxant to facilitate tracheal intubation (1A) and to reduce pharyngeal/laryngeal injury (1C). For RSI use succinylcholine 1 mg/kg or rocuronium 0.9–1.2 mg/kg (1B).", "36377554"),
  ("Deepen block if surgical conditions need improving (1B), but evidence is insufficient to recommend deep block routinely to reduce pain or complications (2C).", "36377554"),
  ("Exclude residual paralysis with ulnar nerve stimulation and quantitative monitoring at the adductor pollicis (1B).", "36377554"),
  ("Use sugammadex for deep, moderate and shallow aminosteroid block (1A). Start neostigmine only after spontaneous recovery to TOF ratio >0.2, and monitor until TOF ratio >0.9 (1C).", "36377554"),
  ("The 2023 ASA practice guidelines focus on the type and site of neuromuscular monitoring and on antagonism, with the aim of reducing residual neuromuscular block.", "36520073"),
 ]),
 ("PONV", [
  ("Fourth consensus (2020, ASER/SAMBA, endorsed by 23 societies): identify high-risk patients, reduce baseline risk, give multimodal prophylaxis and rescue, and implement an institutional PONV protocol; newer agents include second-generation 5-HT3 and NK1 antagonists.", "32467512"),
  ("The fifth consensus guidelines (2026) have seven guidelines: identify risk, reduce baseline risk, give prophylaxis with 2 interventions in adults at any risk, treat PONV when no prophylaxis was given or prophylaxis failed, paediatric PONV, implementation of multimodal prevention and timely rescue, and antiemetics as ERAS elements.", "41237407 W_ponv5"),
  ("Simplified Apfel score: female gender, history of PONV and/or motion sickness, nonsmoking status, and postoperative opioids. With 0, 1, 2, 3 and 4 factors PONV incidence is approximately 10%, 20%, 40%, 60% and 80%; the panel classifies 0, 1–2 and ≥3 factors as low, medium and high risk.", "W_ponv5"),
  ("Baseline risk reduction: minimise perioperative opioids with multimodal analgesia, prefer regional anaesthesia, prefer propofol infusion as the primary anaesthetic, avoid volatile anaesthetics, and ensure adequate hydration. Sugammadex reduces the incidence and severity of PONV (A1), and N2O as maintenance anaesthesia increases PONV.", "W_ponv5"),
  ("The panel continues to recommend general multimodal PONV prevention in adults, with 2 antiemetics in patients with 1–2 risk factors. Enhanced recovery protocols should include at least two antiemetics for PONV prophylaxis.", "W_ponv5"),
  T(["Antiemetic (adult)", "Dose / timing in the fifth consensus full report"], [
    ["Ondansetron", "4 mg by slow IV injection, or 16 mg orally disintegrating tablet 1 h before induction"],
    ["Granisetron", "0.1–3 mg IV at the end of surgery (suggested adult range)"],
    ["Palonosetron", "0.075 mg over 10 s"],
    ["Dexamethasone", "4–8 mg"],
    ["Droperidol", "0.625–1.25 mg; optimal timing is the end of surgery (A1)"],
    ["Haloperidol", "0.5–2 mg IV"],
    ["Aprepitant (IV)", "32 mg as a 30-s IV injection"],
    ["Transdermal scopolamine", "Day of surgery or the night before (onset 2–4 h after application)"],
    ["Promethazine (rescue)", "No apparent dose response at 6.25–25 mg, so the lowest dose is recommended"]],
    "W_ponv5", "Drug doses as quoted in Appendix 1 of the fifth consensus"),
  ("Dexamethasone caused transient postoperative hyperglycaemia in patients with diabetes, and one intraoperative dose did not increase postoperative wound or systemic infection.", "W_ponv5"),
  ("Rescue: give an antiemetic from a different agent and/or pharmacological class; redosing agents of the same class gives no benefit.", "W_ponv5"),
  ("PDNV occurred in 37% of US outpatients in the first 48 h after discharge. Patients at high risk of PDNV should receive prophylactic long-acting antiemetics before discharge (B1).", "W_ponv5"),
  ("Children: adult models such as the Apfel score are poorly suited to paediatric POV. With no risk factors one prophylactic agent (preferably ondansetron or dexamethasone) is recommended, with 1–2 factors a two-agent regimen, and evidence does not conclusively favour routinely adding a third agent. Dexamethasone dose is 0.15 mg/kg up to 4 mg; ondansetron 0.05–0.1 mg/kg.", "W_ponv5"),
 ]),
 ("Malignant hyperthermia and myopathies", [
  ("MH-susceptible patients should receive trigger-free anaesthesia; prophylactic dantrolene is not recommended, and preoperative assessment, intraoperative monitoring and PACU care are otherwise unchanged.", "33131754"),
  ("EMHG guidance covers workstation preparation for MH-susceptible patients, including activated charcoal filters.", "33131754"),
  ("EMHG updated its MH crisis guideline in 2024 (published in Br J Anaesth 2025).", "39482150"),
  ("Early signs of an MH crisis: rising end-tidal CO2, increased oxygen consumption, mixed respiratory and metabolic acidosis, sweating and mottled skin, abnormal heart rate or rhythm, unstable blood pressure, masseter spasm after succinylcholine and generalised rigidity. Later signs: hyperkalaemia, rapid rise in core temperature, very high CK and myoglobin, dark urine, severe arrhythmia or cardiac arrest, and DIC.", "W_emhg24"),
  ("Immediate steps: stop all trigger agents and switch to TIVA, declare an emergency, and hyperventilate (minute volume 2–3 times normal) with 100% O2 at high flow. If available, place activated charcoal filters in the inspiratory and expiratory limbs.", "W_emhg24"),
  ("Dantrolene 2–2.5 mg/kg IV, repeated every 10 min until PaCO2 <6 kPa with normal minute ventilation and falling core temperature. An adult may need a total of 1,200 mg; the 10 mg/kg maximum total dose may need to be exceeded, in which case reconsider the differential diagnosis.", "W_emhg24"),
  ("Cool with 2000–3000 mL of chilled (4–8 °C) IV crystalloid plus surface cooling, and stop cooling once temperature is <38.5 °C.", "W_emhg24"),
  ("Treat hyperkalaemia with IV insulin and dextrose, IV calcium, beta-2 agonists or dialysis, and arrhythmias with amiodarone or magnesium. Monitor for at least 24 h in critical care or a recovery unit, and refer the patient to an MH unit for investigation.", "W_emhg24"),
  ("EMHG 2026 adds perioperative guidance for inherited primary myopathies (congenital, mitochondrial and metabolic myopathies, muscular dystrophies, myotonias, periodic paralyses).", "42532738"),
 ]),
 ("Haemodynamics, ventilation and TIVA", [
  ("POQI 2023: consider GDHT during cardiopulmonary bypass, after cardiac surgery and in hip fracture surgery (weak evidence); not routinely for elective major abdominal surgery; no fixed low-dose inotrope infusions.", "40640043"),
  ("Brazilian Society of Anesthesiology 2026: routine lung-protective intraoperative ventilation with tidal volumes of 6–8 mL/kg predicted body weight.", "42612906"),
  ("Chinese TIVA guideline (2026): 22 recommendations on 12 issues, including depth-of-anaesthesia monitoring and target-controlled versus non-target-controlled infusion.", "41238462"),
 ]),
 ("Safety and special situations", [
  ("A European consensus agreed on 101 perioperative patient-safety practices after reviewing 267 guidelines.", "40514281"),
  ("Breastfeeding (AAGBI 2026): ask every patient with a child <2 years. Anaesthetic and analgesic drugs pass into breast milk in very small amounts; 'pumping and dumping' is unnecessary — 'sleep and keep'.", "41532178"),
  ("Albumin (ICTMG 2024): 12 of 14 recommendations do not suggest albumin in common situations; conditional use only in cirrhosis with large-volume paracentesis or spontaneous bacterial peritonitis.", "38447639"),
 ]),
])

chap("ct", "心胸麻醉 Cardiothoracic anaesthesiology", "Thoracic airway, cardiac bleeding, TAVI, MCS, CPB, heart failure and valves in noncardiac surgery, vascular, heart and lung transplantation", [
 ("Thoracic anaesthesia (EACTAIC 2026)", [
  ("EACTAIC airway consensus: goals of lung isolation and separation, best practice for double-lumen tubes, the role of bronchial blockers, and management of the difficult airway.", "41353026"),
  ("EACTAIC monitoring consensus covers standard and advanced monitoring, respiratory and circulatory monitoring, neuromuscular monitoring and depth of anaesthesia in thoracic surgery.", "41419417"),
 ]),
 ("Cardiac surgery: bleeding and blood management", [
  ("ERAS Cardiac/STS consensus: 30 statements prioritising timely bleeding control, a pre-chest-closure checklist, antifibrinolytics, and stopping antithrombotics at the right time.", "39222899"),
  ("Proposed quality metrics go beyond re-exploration rate to include time to re-exploration, with an objective bleeding scale and viscoelastic-guided algorithms.", "39222899"),
  ("A dedicated 2024 EACTS/EACTAIC/EBCP guideline covers patient blood management in adult cardiac surgery.", "40410063 39385500"),
  T(["Drug", "Before elective cardiac surgery (EACTS/EACTAIC 2024)"], [
    ["Aspirin", "Continue; consider stopping ≥4 days before only with high bleeding risk (redo surgery, severe kidney disease, haematological disease), non-coronary cardiac surgery, or transfusion refusal; restart after CABG as soon as safe, within 24 h"],
    ["P2Y12 inhibitors", "Stop before elective surgery while continuing aspirin: ticagrelor ≥3 days, prasugrel 7 days; clopidogrel stopped >5 days did not increase major bleeding (CURE CABG substudy); cangrelor bridging may be considered in extremely high-risk patients"],
    ["GP IIb/IIIa inhibitors", "Eptifibatide and tirofiban ≥4 h; abciximab ≥12 h"],
    ["UFH / LMWH", "IV UFH 2–4 h; LMWH at least 12 h (depending on type and dose) — a twice-daily dose about 14 h before surgery may leave relatively high anti-FXa activity"],
    ["Fondaparinux", "≥24 h before major surgery; restart after 48 h; generally not for bridging except with a history of HIT"],
    ["VKA", "Stop 4–5 days before to reach INR <1.5; INR usually >1.8: low-dose oral vitamin K 1–2.5 mg; urgent surgery: PCC first-line (FFP second-line) plus vitamin K"],
    ["DOACs", "≥48 h with eGFR >80 mL/min; dabigatran 72 h with eGFR 50–80 and a further 24 h with eGFR 30–50 (contraindicated <30)"]],
    "39385500", "Bridging is recommended only for high thrombotic risk: mechanical heart valve, AF with rheumatic valvular disease, acute thrombotic event within 12 weeks, severe pro-thrombotic defects"),
  ("Residual DOAC activity: calibrated anti-FXa levels <30 ng/mL are considered insignificant for bleeding risk, and a normal diluted thrombin time (<21 s) indicates minimal dabigatran. For non-bleeding emergency patients with high anti-FXa DOAC levels, off-label 4-factor PCC 50 U/kg should be considered; idarucizumab 5 g IV reverses dabigatran.", "39385500"),
  ("Andexanet alfa before cardiac surgery has been associated with heparin resistance during CPB, and the European Medicines Agency advises against its preoperative use in cardiac surgery.", "39385500"),
  ("Preoperative anaemia (WHO): Hb <120 g/L in women and <130 g/L in men. Postpone surgery for 1–3 months of oral iron when feasible; prefer IV iron when surgery is within 2–4 weeks or absorption is impaired. Routine preoperative transfusion for anaemia is not recommended.", "39385500"),
  ("Haemostasis: no prophylactic fibrinogen, but consider fibrinogen when it is <1.5 g/L with persistent microvascular bleeding. Prefer PCC over FFP for bleeding from coagulation factor deficiency; DDAVP is not routine. Transfuse platelets when bleeding with a count <50 × 10^9/L or when bleeding on antiplatelet therapy.", "39385500"),
  ("A protamine-to-heparin ratio <1.0 based on the initial heparin dose is recommended. Avoid modern low-molecular-weight starches in priming or non-priming fluids.", "39385500"),
  ("TXA reduced re-exploration (1.4% vs 2.8%) and any blood product transfusion (37.9% vs 54.7%) in ATACAS. High-dose TXA reduced red-cell transfusion more than low-dose (21.6% vs 26.0%) but seizures were 1.0% vs 0.4%.", "39385500"),
  ("Restrictive transfusion strategies are supported, but tissue oxygen delivery matters more than a fixed Hb threshold. Regular use of cell salvage should be considered, with caution when re-transfusing >1000 mL in patients with BSA <1.5 m², and maintain normothermia and pH near 7.4.", "39385500"),
  ("Delayed re-exploration for bleeding increases morbidity and mortality; early re-exploration, particularly within 4 h, may improve outcomes.", "39385500"),
  ("GDHT may be considered during cardiopulmonary bypass and after cardiac surgery (weak evidence).", "40640043"),
 ]),
 ("TAVI and mechanical circulatory support", [
  ("Italian consensus (2026): default minimalist strategy — local anaesthesia or conscious sedation delivered by anaesthetists — escalating monitoring and anaesthetic depth only for higher-risk cases.", "42242977"),
  ("Randomised trials show conscious sedation is safe in selected TAVI patients, but conversion rates mean careful case selection.", "42242977"),
  ("EACTS 2026: first guidance on pre-emptive temporary mechanical circulatory support (IABP, microaxial flow pump, VA-ECLS) in high-risk adult cardiac surgery, with Heart Team risk stratification.", "41063414"),
 ]),
 ("Regional analgesia", [
  ("ASA 2026: fascial plane blocks are strongly recommended after open cardiothoracic surgery in adults, and conditionally after minimally invasive cardiothoracic surgery.", "41363869"),
  ("In children, fascial plane blocks are strongly recommended after open cardiac or thoracic surgery.", "41363869"),
 ]),
 ("Cardiopulmonary bypass (EACTS/EACTAIC/EBCP 2024)", [
  ("Keep MAP at 50–80 mmHg during CPB with vasoconstrictors or vasodilators, after ensuring adequate anaesthetic depth and pump flow (IA); targeting individual cerebral autoregulation limits should be considered when available (IIaA).", "39955230"),
  ("Estimate pump flow before CPB from body surface area and planned hypothermia; judge adequacy by SvO2, O2 extraction, cerebral oximetry, VCO2 and lactate, for which no validated threshold exists.", "39955230"),
  ("Transfuse red cells on CPB if haematocrit is <18% (Hb 6.0 g/dL) (IC), consider them at 18–24% according to tissue oxygenation (IIbB), and do not transfuse above 24% when oxygen delivery and extraction are acceptable (III).", "39955230"),
  ("Limit oxygenator arterial outlet temperature to 37 °C to avoid hyperthermia (IA). Consider normothermic CPB when oxygen delivery is adequate, to reduce neurocognitive dysfunction (IIaB), and alpha-stat management with moderate hypothermia (IIaB).", "39955230"),
  ("Use a protamine-to-heparin ratio <1.0 (IB), check ACT regularly, treat antithrombin deficiency first with antithrombin concentrate (IB), and do not give prophylactic FFP on CPB (III B).", "39955230"),
  ("Minimise priming volume and use autologous priming (IA); do not add mannitol to the prime routinely (III B); flush the circuit with CO2 before priming (IB).", "39955230"),
  ("Consider methylene blue or terlipressin for refractory vasoplegia (IIaB) and NIRS-guided algorithms to detect cerebral hypoperfusion (IIaB). Polymethylpentene oxygenators are not recommended when volatile agents are given on CPB (III B).", "39955230"),
 ]),
 ("Heart failure, valve disease and pulmonary hypertension in noncardiac surgery", [
  ("Acute heart failure after noncardiac surgery carries up to 44% mortality at 1 year. Prevention: monitor fluid status, avoid hypo- and hypertension, treat pain and anaemia, avoid electrolyte disturbances; use troponin and natriuretic peptides, with a low threshold for echocardiography.", "40838822"),
  ("Aortic stenosis meta-analysis (2026): mortality 3.8% with any degree and 9.6% with severe stenosis; aortic stenosis raised mortality (RR 1.58), myocardial infarction (RR 1.79) and heart failure (RR 2.06).", "41388337"),
  ("Neuraxial anaesthesia in aortic stenosis (61 studies, 3,228 patients, mostly spinal): hypotension needing vasopressors was the commonest complication, with no reported intraoperative cardiovascular collapse or death; it may not be contraindicated in carefully selected patients.", "37880038"),
  ("After TAVI (300 patients), timing within 30 days, urgency and surgical risk did not raise the 30-day composite of death, stroke, MI or major bleeding (19.7%); prosthesis–patient mismatch (aHR 2.33) and paravalvular regurgitation (aHR 3.61) did.", "35797045"),
  ("Pulmonary hypertension: 30-day mortality is 2–18% after elective and 15–50% after emergency noncardiac surgery, mostly from acute RV failure precipitated by tachycardia, hypotension, fluid shifts or a rise in pulmonary vascular resistance.", "33612249"),
 ]),
 ("Vascular surgery", [
  ("GALA (3,526 patients): 30-day stroke, MI or death was 4.8% under general and 4.5% under local anaesthesia (RR 0.94); choose the technique individually with the surgeon and patient.", "19041130"),
  ("Cochrane 2021 (16 RCTs, 4,839 patients): stroke 3.2% with local vs 3.5% with general anaesthesia, and stroke or death 3.5% vs 4.1%; the evidence supports either approach.", "34642940"),
  ("ESVS 2024 AAA guideline: 160 recommendations, including permissive hypotension and aortic occlusion balloon for ruptured AAA, and early complications such as abdominal compartment syndrome and colonic ischaemia.", "38307694"),
 ]),
 ("Heart and lung transplantation", [
  ("ISHLT guidelines for the care of heart transplant recipients (2023).", "37080658"),
  ("DCD heart procurement uses a direct strategy or normothermic regional perfusion, with new cold-storage and ex vivo perfusion options; outcomes have steadily improved.", "38981770"),
  ("ISHLT consensus on perioperative ECLS in lung transplantation (Delphi): 50 preoperative, 39 intraoperative and 22 postoperative recommendations.", "41105058 39453286 40455186"),
  ("Grade 3 primary graft dysfunction occurred in 25.7% of 1,528 lung recipients, rose from 14.3% to 38.2% over the study, and increased 1-year mortality (OR 1.7); salvage ECMO for PGD was associated with higher mortality (OR 1.9), whereas bridging was not.", "36216694"),
 ]),
])

chap("neuro", "神經麻醉 Neuroanaesthesiology", "Postoperative delirium, brain death, CSF leak, awake craniotomy, aSAH, thrombectomy, spinal neuromonitoring", [
 ("Postoperative delirium (ESAIC update 2024)", [
  ("POD is defined by DSM-5 and should be screened with a validated tool at least daily for ≥3 days, starting in PACU or by postoperative day 1.", "37599617"),
  ("Anaesthetists control modifiable precipitants: depth of anaesthesia, analgesia and haemodynamic stability.", "37599617"),
  ("Suggest index-based EEG guidance of anaesthetic depth, and multiparameter EEG monitoring (burst suppression, density spectral array), to reduce POD (weak, low certainty).", "37599617"),
  ("Treatment: low-dose haloperidol, given as boluses for short-term symptom control, if non-pharmacological measures fail; dexmedetomidine may be used to treat POD after cardiac surgery (weak).", "37599617"),
 ]),
 ("Brain death and intracranial pressure", [
  ("2023 AAN/AAP/CNS/SCCM consensus merges adult and paediatric BD/DNC determination into one guideline (85 recommendations), adding guidance for ECMO, targeted temperature management and primary infratentorial injury.", "37821233"),
  ("Brussels consensus (2025): 34 recommendations for non-invasive ICP monitoring in TBI where invasive systems are unavailable, with algorithms for escalating and de-escalating treatment.", "39847066"),
  ("French ICU consensus on severe acute encephalopathy: 39 recommendations on ICU admission, clinical scores, EEG, neuroimaging and neuromonitoring.", "40113665"),
 ]),
 ("Spontaneous intracranial hypotension", [
  ("Consider SIH in any orthostatic headache; first-line imaging is contrast MRI of the brain and whole spine.", "37147116"),
  ("First-line treatment is a non-targeted epidural blood patch, performed as early as possible.", "37147116"),
 ]),
 ("Awake craniotomy", [
  ("Awake craniotomy allows maximal resection of lesions in or near eloquent cortex; no anaesthetic approach has been shown superior, and in experienced hands failure occurs in fewer than 2% of cases.", "31107256"),
  ("Meta-analysis (18 studies): monitored anaesthesia care had lower failure than asleep-awake-asleep (1% vs 4%, OR 0.28) and shorter surgery (mean difference −48.76 min), whereas asleep-awake-asleep had fewer intraoperative seizures (4% vs 10%).", "31972627"),
  ("Dexmedetomidine-based MAC (22 studies, 2,137 patients): surgical outcomes, conversion to general anaesthesia and respiratory complications were similar, but intraoperative seizures were more frequent without dexmedetomidine (RR 4.26).", "39079421"),
  ("Selection for MAC focuses on airway risk (respiratory depression and obstruction); analgesia comes mainly from scalp nerve blocks or infiltration, and transient temporal pain is common even with effective local anaesthesia.", "39923769"),
 ]),
 ("Aneurysmal subarachnoid haemorrhage", [
  ("ESO/EANS/ESMINT 2026: case fatality is about 40%. Recommended: oral nimodipine, and coiling over clipping when both are equally suitable in patients in good clinical condition.", "42095754"),
  ("Recommended against: routine antifibrinolytics before aneurysm treatment, and tirilazad, statins, magnesium sulphate or endothelin receptor antagonists. No evidence-based recommendation is possible for prophylactic antiplatelets, lumbar drainage, induced hypertension or endovascular vasospasm treatment.", "42095754"),
  ("Expert consensus: treat in a neuro-ICU or high-care unit at a centre managing ≥70 aSAH patients per year (≥35 in remote areas), and treat the ruptured aneurysm within 24 h of ictus when the dedicated team is available.", "42095754"),
  ("The AHA/ASA 2023 aSAH guideline replaces the 2012 version. The Neurocritical Care Society 2023 GRADE guideline made strong recommendations for five PICO questions and found insufficient evidence for six.", "37212182 | 37202712"),
 ]),
 ("Anaesthesia for endovascular thrombectomy", [
  ("Updated meta-analysis (10 RCTs, 2025): general anaesthesia gave higher successful reperfusion than conscious sedation, with no difference in 90-day functional independence or mortality; it caused more hypotension and longer door-to-puncture time (moderate certainty).", "41923549"),
  ("Posterior circulation stroke (8 studies, 1,777 patients): general anaesthesia was associated with lower odds of functional independence (OR 0.55) and higher mortality than conscious sedation (OR 1.83), with substantial heterogeneity.", "36156053"),
  ("The 2026 AHA/ASA stroke guideline recommends against routine intensive post-reperfusion systolic blood pressure lowering and against intensive glucose control to 80–130 mg/dL.", "42809101"),
 ]),
 ("Spine surgery and neuromonitoring", [
  ("AO Spine 2024: use intraoperative neurophysiological monitoring in high-risk spine surgery (strong, low-quality evidence), identify high-risk patients proactively, discuss them in a multidisciplinary team and follow an intraoperative protocol.", "38526921"),
  T(["Modality", "Sensitivity", "Specificity"], [
    ["SSEP", "67.5%", "96.8%"],
    ["MEP", "90%", "95.6%"],
    ["EMG", "48.3%", "92.9%"],
    ["Multimodal", "91%", "93.8%"]],
    "38526921", "Pooled accuracy of IONM for intraoperative spinal cord injury (AO Spine 2024 meta-analysis)"),
  ("AAN and ACNS (2012): SSEPs and transcranial MEPs effectively predict paraparesis, paraplegia and quadriplegia in spinal surgery; combining modalities maximises sensitivity and specificity.", "32985340"),
 ]),
])

chap("peds", "小兒麻醉 Paediatric anaesthesiology", "Fasting, airway, neurotoxicity, PICU, congenital heart disease, laryngospasm, PONV and pain assessment", [
 ("Fasting (ESAIC 2022)", [
  ("Clear fluids until 1 h and breast milk until 3 h before anaesthesia, with early postoperative feeding (GRADE 1B–1C).", "34857683"),
  ("Gastric ultrasound may help decision-making, and a controlled 'light breakfast' may be tolerated.", "34857683"),
 ]),
 ("Airway", [
  ("Neonates and infants (ESAIC/BJA 2024): use etomidate or ketamine with a neuromuscular blocking agent; videolaryngoscopy is first choice, with apnoeic oxygenation during the attempt.", "42546548"),
  ("Limit attempts and change technique or provider after each failure; use a supraglottic airway for rescue, a stylet with hyperangulated blades, and capnography to confirm intubation.", "42546548"),
  ("Lidocaine airway topicalisation in children: 21 consensus recommendations across dosing, recovery, adverse reactions, institutional responsibility and learning from events.", "40717423"),
 ]),
 ("Anaesthesia and the developing brain", [
  ("GAS trial: just under 1 h of sevoflurane GA in early infancy did not change full-scale IQ at 5 years compared with awake-regional anaesthesia (difference 0.23 points, 95% CI −2.59 to 3.06).", "30782342"),
 ]),
 ("Regional analgesia", [
  ("ASA 2026: fascial plane blocks strongly recommended after open cardiac or thoracic surgery in children, and conditionally recommended after open hernia repair.", "41363869"),
 ]),
 ("Paediatric critical care", [
  ("Surviving Sepsis Campaign paediatric guideline 2026: 61 statements, only five strong recommendations; most aspects of care rest on low-certainty evidence.", "41869844"),
  ("PALICC-2 (2023) updates diagnosis and management of paediatric ARDS across 11 topics, including ventilatory and non-invasive support, ECMO and resource-limited settings.", "36661420"),
  ("SCCM 2022 PANDEM guideline covers pain, sedation, iatrogenic withdrawal, neuromuscular blockade, delirium, PICU environment and early mobility in critically ill children.", "35119438"),
  ("TAXI-CAB (2022): evidence-based recommendations and expert consensus on plasma and platelet transfusion in critically ill children.", "34989711"),
  ("Paediatric traumatic haemorrhagic shock consensus: 21 statements on blood products, prehospital transfusion, haemostatic adjuncts, tourniquets, prehospital airway and blood pressure, and viscoelastic testing.", "36245074"),
 ]),
 ("Congenital heart disease for noncardiac surgery", [
  ("Moderate to severe CHD affects about 6 per 1,000 live-born term infants; high-risk lesions include single ventricle, Williams–Beuren syndrome, pulmonary hypertension, cardiomyopathies and ventricular assist devices.", "31345716"),
  ("Perioperative cardiac arrest is more frequent in CHD, with highest risk in single ventricle physiology (especially before cavopulmonary anastomosis), severe or suprasystemic pulmonary hypertension, complex lesions and cardiomyopathy with reduced function.", "30710405"),
  ("The superior cavopulmonary connection (bidirectional Glenn), usually at 3–6 months, increases effective pulmonary blood flow and reduces ventricular volume load as an intermediate stage before Fontan.", "32646291"),
  ("AHA/ACC recommend that elective surgery for patients with Fontan circulation be performed in an adult congenital heart disease centre when possible.", "34023201"),
  ("About 50% of newborns with Down syndrome have congenital heart disease.", "40478145"),
 ]),
 ("Unanticipated difficult airway in children", [
  ("UK APA guidelines (Delphi of 27 consultant anaesthetists) give three algorithms for the unanticipated difficult airway in children aged 1–8 years in non-specialist settings.", "25684039"),
  ("AIDAA 2025 (ages 1–12 years): after a failed first attempt, call for help and keep SpO2 >95%; a more experienced operator may retry after reoptimising position and devices, with a second-generation SGA or facemask as rescue in a circular algorithm.", "41293146"),
  ("If ventilation fails with SGA or facemask, declare complete ventilation failure and prepare an emergency surgical airway, chosen by age and availability of trained surgical help; give parents an 'Airway Alert Card' afterwards.", "41293146"),
 ]),
 ("Laryngospasm and respiratory adverse events", [
  ("Laryngospasm is an exaggerated protective glottic closure reflex; if unrelieved it can cause pulmonary oedema, dysrhythmias, cardiac arrest and death.", "31587728"),
  ("In 276,832 paediatric procedural sedations laryngospasm occurred in 3.3 per 1,000; risk rose with younger age, higher ASA class, URI (aOR 3.94), airway procedures (aOR 3.73) and propofol combined with ketamine or dexmedetomidine rather than propofol alone.", "35752522"),
  ("After laryngospasm, 19.7% desaturated below 70% for more than 30 s, 5.3% were intubated, 1.1% aspirated and 0.2% had cardiac arrest.", "35752522"),
  ("Lidocaine prevents laryngospasm in children (RR 0.46), both intravenously and topically.", "27586012"),
  ("Magnesium (13 RCTs, 953 children) reduced laryngospasm overall (OR 0.48); the effect was seen with local but not intravenous magnesium.", "39089452"),
  ("In children with URTI, LMA and tracheal tube did not differ in laryngospasm, apnoea or desaturation, but LMA reduced cough.", "30059398"),
  ("Reading a simple laryngospasm algorithm 5 min before a simulation improved trainees' technical and non-technical scores.", "35514945"),
 ]),
 ("PONV and pain assessment", [
  ("MPOG paediatric PONV risk factors: age ≥3 years, volatile ≥30 min, PONV history, long-acting opioids, female ≥12 years and high-risk procedure; PONV-04 asks for 1 agent for 1 factor, 2 for 2, and 3 for 3 or more.", "37235529"),
  ("In 14,747 cases, guideline-directed prophylaxis reduced PONV mainly in children with 1–2 risk factors; adding a third agent did not further reduce risk.", "37235529"),
  ("In 3,772 children, adherence to the fourth PONV consensus was 32.5%, and non-adherence was associated with more PONV at 24 h (4.4% vs 2.7%).", "39774167"),
  ("FLACC is supported for postoperative pain assessment in children aged 0–10 years in PACU, PICU and wards, although test–retest data are lacking.", "37064956"),
  ("Children with cognitive impairment: NCCPC-PV (ICC 0.76) and FLACC (ICC 0.87) have the strongest evidence for validity and reliability.", "35271756"),
  ("Chronic postsurgical pain (>3 months) affects 28.2% of children after mostly major surgery, and 31% after spinal fusion.", "39909546"),
 ]),
])

chap("ob", "產科麻醉 Obstetric anaesthesiology", "Neuraxial and coagulation, ERAC, postpartum haemorrhage, pre-eclampsia, obstetric airway, AFE, sepsis", [
 ("Neuraxial procedures and coagulation", [
  ("SOAP 2021: with a platelet count ≥70 × 10⁹/L, spinal epidural haematoma risk is likely very low in gestational thrombocytopenia, ITP and hypertensive disorders of pregnancy, absent other risk factors.", "33861047"),
  ("Up to 12% of obstetric patients have thrombocytopenia; take a bleeding history and establish the cause before admission for delivery.", "33861047"),
  ("Spinal/epidural haematoma likely occurs in 1:10 000 to 1:200 000 neuraxial procedures; a 2025 Delphi gives thresholds for 11 platelet and coagulation disorders.", "39952359"),
 ]),
 ("Enhanced recovery after caesarean (ERAS Society 2026)", [
  ("Antenatal/preoperative (6 interventions): patient education, staff education, optimising comorbidities such as anaemia, obesity, hypertension and diabetes, and chlorhexidine skin preparation.", "40335350"),
  ("Intraoperative (10 categories) include antiemetic prophylaxis, prevention of spinal hypotension, normothermia, euvolaemia, optimal uterotonic use and multimodal analgesia.", "40335352"),
  ("Postoperative (13 interventions) include early drinking, feeding, mobilisation and catheter removal, scheduled acetaminophen and NSAIDs, oral rescue opioids, VTE prophylaxis and anaemia treatment.", "40335351"),
  ("SOAP's 2021 ERAC consensus focuses on the anaesthesia-related components of the pathway, with the level of evidence for each recommendation.", "33177330"),
 ]),
 ("Analgesia, breastfeeding and standards", [
  ("SOAP/SMFM/ASRA 2025: pain-management framework for pregnant patients with opioid use disorder, covering prenatal optimisation, labour analgesia, post-delivery analgesia and medication management for OUD (buprenorphine, methadone).", "39504271"),
  ("After anaesthesia, breastfeeding patients can continue feeding without discarding milk.", "41532178"),
  ("European minimum standards for obstetric analgesia and anaesthesia departments define safety-critical practice standards.", "33074944"),
 ]),
 ("Postpartum haemorrhage", [
  ("WOMAN trial (20,060 women): tranexamic acid 1 g IV, with a second 1 g if bleeding continued after 30 min or restarted within 24 h, reduced death from bleeding (1.5% vs 1.9%, RR 0.81), especially when given within 3 h of birth (RR 0.69). It did not reduce hysterectomy, and thromboembolic events did not differ; give it as soon as possible after bleeding starts.", "28456509"),
  ("E-MOTIVE (80 hospitals, 210,132 vaginal births): a calibrated blood-collection drape plus a first-response bundle (uterine massage, oxytocics, tranexamic acid, IV fluids, examination, escalation) cut severe PPH ≥1000 mL, laparotomy for bleeding or death from bleeding from 4.3% to 1.6% (RR 0.40).", "37158447"),
  ("With the drape and bundle, PPH detection rose from 51.1% to 93.1% and bundle use from 19.4% to 91.2%.", "37158447"),
  ("Caesarean birth (international Delphi 2024): detect PPH intraoperatively by quantitative blood loss plus haemodynamic monitoring, and trigger the first response at ≥500 mL with continued bleeding or haemodynamic instability, whichever comes first, with immediate uterotonics and tranexamic acid.", "38719306"),
  ("After caesarean, detect PPH mainly by frequent haemodynamic monitoring and signs of internal bleeding, supplemented by cumulative quantitative or visual blood loss.", "38719306"),
  ("SOGC Guideline No. 431 (2022) covers prevention, recognition and treatment of postpartum haemorrhage and haemorrhagic shock, graded with GRADE, for the whole team including anaesthesiologists.", "36567097"),
 ]),
 ("Pre-eclampsia and eclampsia", [
  ("Pre-eclampsia complicates 2–8% of pregnancies; blood pressure above 160/110 mmHg defines severe features, and HELLP involves platelets <100 × 10⁹/L with liver enzymes more than twice normal.", "39764814"),
  ("Treat blood pressure ≥160/110 mmHg that persists 15 min later with IV labetalol or hydralazine or oral immediate-release nifedipine.", "39764814"),
  ("Magnesium sulfate halved the risk of eclampsia (MAGPIE); prophylaxis starts at labour, induction or before caesarean and continues 12–24 h postpartum. Without IV access: 10 g IM (5 g in each buttock), then 5 g every 4 h.", "39764814"),
  ("Eclampsia: magnesium loading 4 or 6 g IV over 15–20 min, then 1 or 2 g/h; 2 g/h gives more stable therapeutic levels, and women with BMI ≥35 kg/m² more often reach them with 6 g then 2 g/h.", "39330315"),
  ("Continue maintenance only if tendon reflexes are present, respiratory rate is >12/min and urine output exceeds 100 mL in 4 h; use 1 g/h if creatinine >1.2 mg/dL or oliguria. Antidote: 10 mL of 10% calcium gluconate IV over 5 min.", "39330315"),
  ("Magnesium levels: therapeutic 4–7 mEq/L; loss of tendon reflexes at 8–10 mEq/L; respiratory depression at 15 mEq/L; high risk of cardiac arrest at ≥20 mEq/L.", "39330315"),
  ("Antihypertensive doses: labetalol 10–20 mg IV over 2 min, then 20–80 mg every 20–30 min to 300 mg/24 h; hydralazine 5–10 mg IV, avoided if heart rate >100/min; immediate-release nifedipine 10 mg repeated every 20 min, maximum 180 mg/day.", "39330315"),
  ("In stable, non-bleeding women, transfuse platelets if <50,000/μL before caesarean or <20,000/μL for vaginal delivery.", "39330315"),
  ("Start labour epidural early when not contraindicated. Clinically significant desaturation during airway management occurred twice as often with hypertensive disorders of pregnancy, compounded by BMI.", "39764814"),
  ("Without a labour epidural, spinal is the technique of choice for caesarean in pre-eclampsia, with milder spinal hypotension than in normotensive women. In eclampsia, an audit suggests spinal is safe with GCS >14 and fewer than two seizures.", "39764814"),
  ("For general anaesthesia, lower systolic pressure to <160 mmHg before induction; blunt the intubation response with magnesium 30 mg/kg IV after induction (45 mg/kg if magnesium-naïve), or with esmolol, labetalol, nitroglycerine, opioids, dexmedetomidine or lidocaine.", "39764814"),
 ]),
 ("General anaesthesia for caesarean and the obstetric airway", [
  ("OAA/DAS 2015: before induction, agree with the obstetric team whether to wake or proceed if intubation fails. Overriding reasons to proceed are maternal compromise unresponsive to resuscitation and acute irreversible fetal compromise; periglottic swelling or ongoing obstruction despite optimised SAD or facemask means waking.", "26449292"),
  ("Cricoid pressure: 10 N before, rising to 30 N after loss of consciousness; reduce or remove it if laryngoscopy or ventilation is difficult, and release it to insert a SAD.", "26449292"),
  ("Propofol is now preferred to thiopental, and NAP5 linked obstetric awareness to thiopental doses <4 mg/kg. Rocuronium 1.0–1.2 mg/kg with sugammadex backup is an alternative to suxamethonium, which raises oxygen consumption and may cause earlier desaturation.", "26449292"),
  ("A third intubation attempt should only be made by an experienced anaesthetist; the preferred rescue is a second-generation SAD with gastric drain. In 'can't intubate, can't oxygenate', follow DAS front-of-neck access, and if that fails start the cardiac arrest protocol including delivery.", "26449292"),
  ("Gastric emptying is delayed in labour (more with systemic opioids) and only partly restored by epidural analgesia. On ultrasound, antral area >608 mm² semirecumbent, >719 mm² right lateral or >960 mm² right lateral semirecumbent suggests a full stomach (>1.5 mL/kg).", "41258806"),
 ]),
 ("Amniotic fluid embolism", [
  ("SMFM 2016: consider AFE in sudden cardiorespiratory collapse during labour or soon after delivery; it remains a clinical diagnosis with no confirmatory laboratory test (GRADE 1C).", "26987420"),
  ("Give immediate high-quality CPR; after arrest, deliver immediately if the fetus is ≥23 weeks (GRADE 2C). Support oxygenation and ventilation, use vasopressors and inotropes as needed, avoid excessive fluid, and assess clotting early with massive transfusion protocols for bleeding.", "26987420"),
  ("SMFM 2021 published a checklist for the initial management of AFE as a cognitive aid.", "33417901"),
  ("Meta-analysis (two case-control studies, 272 patients): platelet transfusion (aOR 0.23) and fibrinogen (aOR 0.44) were more common in survivors, while tranexamic acid, FFP, factor VIIa and hysterectomy showed no association with survival.", "41461384"),
 ]),
 ("Maternal sepsis (SMFM 2023)", [
  ("Consider sepsis in pregnant or postpartum patients with unexplained end-organ damage and suspected infection, regardless of fever (GRADE 1C), and treat sepsis and septic shock as emergencies.", "37236495"),
  ("Measure lactate (1B), take cultures before antibiotics if this causes no substantial delay, and give empiric broad-spectrum antimicrobials ideally within 1 h for septic shock or likely sepsis (1C).", "37236495"),
  ("Give 1–2 L balanced crystalloid IV within the first 3 h for hypotension or hypoperfusion (1C); balanced crystalloid is first-line (1B), starches and gelatin should not be used (1A), and dynamic preload measures guide further fluid.", "37236495"),
  ("Norepinephrine is the first-line vasopressor (1C); suggest IV corticosteroids if vasopressors are still needed (2B); give pharmacological VTE prophylaxis in septic shock (1B); start insulin at glucose >180 mg/dL (2C).", "37236495"),
  ("With a suspected or confirmed uterine source, deliver or evacuate the uterus promptly regardless of gestational age (1C).", "37236495"),
 ]),
])
