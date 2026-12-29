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
  ("Fifth Consensus Guidelines for the Management of Postoperative Nausea and Vomiting (executive summary, Anesth Analg 2026).", "41237407"),
  ("Surviving Sepsis Campaign 2026 international guidelines for adults, published together with a paediatric guideline.", "41869847 41869844"),
  ("European Malignant Hyperthermia Group: updated 2024 guideline on recognition and management of an MH crisis.", "39482150"),
  ("2024 EACTS/EACTAIC guidelines on patient blood management in adult cardiac surgery (with EBCP).", "40410063"),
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
  ("The fifth consensus guidelines were published in 2026.", "41237407"),
 ]),
 ("Malignant hyperthermia and myopathies", [
  ("MH-susceptible patients should receive trigger-free anaesthesia; prophylactic dantrolene is not recommended, and preoperative assessment, intraoperative monitoring and PACU care are otherwise unchanged.", "33131754"),
  ("EMHG guidance covers workstation preparation for MH-susceptible patients, including activated charcoal filters.", "33131754"),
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

chap("ct", "心胸麻醉 Cardiothoracic anaesthesiology", "Thoracic airway and monitoring, cardiac bleeding, TAVI, mechanical support", [
 ("Thoracic anaesthesia (EACTAIC 2026)", [
  ("EACTAIC airway consensus: goals of lung isolation and separation, best practice for double-lumen tubes, the role of bronchial blockers, and management of the difficult airway.", "41353026"),
  ("EACTAIC monitoring consensus covers standard and advanced monitoring, respiratory and circulatory monitoring, neuromuscular monitoring and depth of anaesthesia in thoracic surgery.", "41419417"),
 ]),
 ("Cardiac surgery: bleeding and blood management", [
  ("ERAS Cardiac/STS consensus: 30 statements prioritising timely bleeding control, a pre-chest-closure checklist, antifibrinolytics, and stopping antithrombotics at the right time.", "39222899"),
  ("Proposed quality metrics go beyond re-exploration rate to include time to re-exploration, with an objective bleeding scale and viscoelastic-guided algorithms.", "39222899"),
  ("A dedicated 2024 EACTS/EACTAIC guideline covers patient blood management in adult cardiac surgery.", "40410063"),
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
])

chap("neuro", "神經麻醉 Neuroanaesthesiology", "Postoperative delirium, neuromonitoring, brain death, CSF leak", [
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
])

chap("peds", "小兒麻醉 Paediatric anaesthesiology", "Fasting, neonatal airway, neurotoxicity, PICU guidelines", [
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
])

chap("ob", "產科麻醉 Obstetric anaesthesiology", "Neuraxial and coagulation, enhanced recovery after caesarean, opioid use disorder", [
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
])
