# $\color{#00c853}{\text{Tracker စာရင်းနှင့် ခွဲခြမ်းစိတ်ဖြာမှု လမ်းညွှန်}}$

ဒီဖိုင်က **AI model တွေကို မတွဲခင် object tracking component ကိုသာ** စမ်းသပ်ပြီး ခွဲခြမ်းစိတ်ဖြာဖို့ ရည်ရွယ်တယ်။ နောက်ပိုင်းမှာ AI detector, ReID, motion predictor စတာတွေကို တွဲပေးမယ်။

- ဖိုင်: `./tracker_list.md`
- ဆက်စပ်ဖိုင်: `./md_lists.md`, `./README/00_all_tracker_benchmark.md`, `./README/01_bytetracker_analysis.md`

## $\color{red}{\text{ရည်ရွယ်ချက်}}$

- Tracking နဲ့ AI ကို သီးခြားအစိတ်အပိုင်းအဖြစ် ခွဲထားပါ။
- Tier 1, Tier 2 ကို အရင် နားလည်ပြီးမှ AI နဲ့ တွဲပါ။
- Tracker တိုင်းကို အတူတူ နှိုင်းယှဉ်လို့ရအောင် တူညီတဲ့ အချက်အလက်တွေ မှတ်ပါ။

## $\color{red}{\text{စမ်းသပ်မည့် Tracker စာရင်း}}$

### $\color{cyan}{\text{Tier 1 — Classical Trackers}}$

Neural network လုံးဝမပါတဲ့ trackers။ Mechanics — state representation, motion model, update rule, failure modes တွေကို လေ့လာပါ။

| Tracker | Core idea | Priority | Dataset | စမ်းကြည့်ရမယ့် အချက် |
|---|---|---|---|---|
| Kalman Filter | Linear Gaussian state estimation (constant velocity / acceleration) | P0 | MOT17 | ကြိုတင်ခန့်မှန်းချက် နဲ့ ground truth ကွာဟချက် |
| Particle Filter (Condensation) | Sequential Monte Carlo, multi-modal belief | P2 | OTB-100 | Ambiguity နဲ့ occlusion ကိုင်တွယ်ပုံ |
| Mean Shift / CamShift | Colour histogram ပေါ်က density gradient, adaptive window | P2 | OTB-100 | Generative baseline, မြန်နှုန်း |
| MOSSE (2010) | Minimum Output Sum of Squared Error correlation filter | P2 | OTB-100 | မြန်နှုန်း, DCF မိသားစုရဲ့ အစ |
| KCF / DCF (2015) | Circulant sample တွေနဲ့ kernelized correlation filter | P1 | OTB-100 | Scale, occlusion, CSRT / ECO နဲ့ နှိုင်းယှဉ် |
| DSST / fDSST (2014/17) | သီးခြား scale-estimation filter bank | P2 | OTB-100 | Scale ပြောင်းလဲမှု ကိုင်တွယ်ပုံ |
| CSRT (2017) | DCF ထဲမှာ channel + spatial reliability weights | P1 | OTB-100 | တိကျမှု နဲ့ မြန်နှုန်း ညှိယူပုံ |
| ECO (2017) | Factorized convolution + decoupled model update | P2 | LaSOT | Efficient DCF ရဲ့ ကန့်သတ်ချက် |
| STAPLE (2017) | Correlation template + colour statistics ပေါင်းစပ် | P2 | OTB-100 | Cue နှစ်ခု ပေါင်းစပ်ပုံ |
| TLD (2010) | Tracking + Detection + Learning, long-term re-acquisition | P1 | LaSOT | Long-term re-acquisition, detector နဲ့ တွဲပုံ |
| Lucas–Kanade / Farneback | Sparse / dense point correspondence | P2 | — | Point-tracker အခြေခံ |

### $\color{cyan}{\text{Tier 2 — Tracking-by-Detection MOT}}$

Tracker ကိုယ်တိုင်က algorithm သီးသန့် (Kalman + assignment + buffers)။ Detector က လဲလို့ရတဲ့ black box ဖြစ်တယ်။ AI detector ကို နောက်မှ လဲထည့်လို့ရလို့ အသင့်တော်ဆုံးအုပ်စု။

| Tracker | Core idea | Priority | Dataset | စမ်းကြည့်ရမယ့် အချက် |
|---|---|---|---|---|
| SORT (2016) | Kalman prediction → IoU matrix → Hungarian assignment | P0 | MOT17 | Reference baseline, minimal LOC |
| ByteTrack (2022) | Two-pass association: high-conf ပြီးမှ low-conf detections | P0 | MOT17, DanceTrack | Low-confidence detections ပြန်သုံးပုံ |
| DeepSORT (2017) | SORT + appearance descriptor + cascade matching + Mahalanobis | P1 | MOT17 | Appearance / ReID ထည့်ထားရာ seam |
| OC-SORT (2023) | Observation-centric motion, virtual trajectories | P1 | DanceTrack | Occlusion မှာ ခိုင်မာမှု |
| BoT-SORT (2022) | Refined KF state vector + camera-motion compensation + ReID fusion | P1 | MOT17, SportsMOT | Camera motion နဲ့ appearance fusion |
| StrongSORT (2023) | DeepSORT upgrade (EMA appearance, NSA Kalman, two-stage association) | P2 | MOT17 | Incremental engineering ရဲ့ အကျိုး |

### $\color{cyan}{\text{Tier 3 — ရွှေ့ဆိုင်းထားသော Deep Trackers}}$

SiamFC → SiamRPN++ → SiamMask, ATOM / DiMP, TransT, STARK, MixFormer, OSTrack, LightTrack (lightweight NAS — `./lighttracker_testing/` နဲ့ ဆက်စပ်နိုင်)။

ဒီတွေက AI model စစ်စစ်ဖြစ်လို့ tracker component ကို အရင် နားလည်ပြီးမှ ဆက်လေ့လာပါ။

### $\color{cyan}{\text{Tier 4 — Frontier Trackers}}$

Transformer / sequence trackers, long-term (KeepTrack), foundation-model trackers (SAM 2 tracking), promptable / VLM trackers။ roadmap အဖြစ် 2025 survey ကို ကြည့်ပါ။

## $\color{red}{\text{စမ်းသပ်မည့် အစဉ်}}$

1. Kalman Filter
2. SORT
3. ByteTrack
4. KCF / DCF
5. TLD
6. OC-SORT
7. BoT-SORT
8. DeepSORT

အကြောင်းပြချက် — အခြေခံ state estimation → အရိုးရှင်းဆုံး MOT → လက်တွေ့ baseline → classical peak → detector နဲ့ တွဲပုံ → occlusion ပြင်ဆင်ချက် → အကောင်းဆုံး pipeline → appearance fusion။

## $\color{red}{\text{အဆင့်ဆင့် ခွဲခြမ်းစိတ်ဖြာနည်း}}$

1. **ပတ်ဝန်းကျင် ပြင်ဆင်ပါ** — `./bytetracker_testing/.venv` ဖန်တီးပြီး requirements ထည့်ပါ။ Detector (YOLO / YOLOX) နဲ့ tracker repo တွေကို clone လုပ်ပါ။
2. **Baseline ရွေးပါ** — SORT ကို အရင်ဆုံး run ပြီး output format (frame, id, x, y, w, h, conf) ကို တည်ငြိမ်စေပါ။
3. **Dataset ရွေးပါ** — MOT17 (standard), DanceTrack (occlusion / motion), SportsMOT (crowd), LaSOT (long-term)။
4. **Detection ပြင်ဆင်ပါ** — tracker တိုင်းကို အတူတူ detections ပေးပါ (fair comparison)။ Cached detection file အဖြစ် သိမ်းပါ။
5. **Tracker run လုပ်ပါ** — config ကို မှတ်ပါ (thresholds, association, KF params)။ Output ကို `./results/<tracker>/` ထဲ သိမ်းပါ။
6. **Metric တွက်ပါ** — HOTA, IDF1, MOTA, IDsw, FPS။ Ground truth နဲ့ တိုက်စစ်ပါ။
7. **Qualitative ပြန်ကြည့်ပါ** — video / frame overlay ထုတ်ပြီး မှားတဲ့ နေရာတွေကို မှတ်ပါ။
8. **Failure case ခွဲခြမ်းစိတ်ဖြာပါ** — occlusion, crowding, camera motion, scale change, fast motion, appearance change, similar-looking objects။
9. **Component ခွဲခြမ်းစိတ်ဖြာပါ** — motion / appearance / association / update က ဘယ်အပိုင်းက အောင်မြင်စေလဲ ဆိုတာ ablation လုပ်ပါ။
10. **AI-insertion point ရှာပါ** — detector, ReID feature, association score, motion predictor တွေကို ဘယ်နေရာမှာ လဲလို့ရလဲ မှတ်ပါ။
11. **မှတ်တမ်းတင်ပါ** — `./README/00_all_tracker_benchmark.md` နဲ့ `./README/01_bytetracker_analysis.md` ထဲ ရေးပါ။ `./md_lists.md` ကို update လုပ်ပါ။
12. **နှိုင်းယှဉ်ဇယား ပြင်ဆင်ပါ** — tracker အချင်းချင်း table နဲ့ ရလဒ်ချုပ်ပါ။

## $\color{red}{\text{မှတ်တမ်း ပုံစံ}}$

Tracker တိုင်းအတွက် ဒီအချက်တွေကို တူညီစွာ မှတ်ပါ —

- Input အမျိုးအစား — frame လား, detections လား
- State vector
- Motion model
- Appearance model
- Association method
- Update policy
- Occlusion handling
- Long-term support
- Speed (FPS)
- External dependencies
- Failure modes
- License
- **AI-insertion points** — detector, feature extractor, motion predictor စတာတွေကို ဘယ်နေရာမှာ လဲလို့ရလဲ

## $\color{red}{\text{Dataset နှင့် Metric}}$

- MOT — MOT17 / MOT20, DanceTrack, SportsMOT → HOTA, IDF1, MOTA, IDsw
- SOT — OTB-100, LaSOT, GOT-10k → AUC, precision, success

## $\color{red}{\text{Workspace ဖိုင်လမ်းကြောင်းများ}}$

- `./tracker_list.md` — ဒီဖိုင်
- `./kalman_filter_testing/` — Kalman Filter scripts နှင့် ရလဒ်များ
- `./sort_testing/` — SORT scripts နှင့် ရလဒ်များ
- `./bytetracker_testing/` — scaffolding (အောက်က scripts ဗလာ)
- `./lighttracker_testing/` — scaffolding (အောက်က scripts ဗလာ)
- `./README/00_all_tracker_benchmark.md` — Kalman Filter နှင့် SORT ရလဒ်များ
- `./README/01_bytetracker_analysis.md` — ဗလာ
- `./md_lists.md` — markdown ဖိုင်စာရင်း

## $\color{red}{\text{References}}$

References:

- [Object Tracking: A Comprehensive Survey From Classical Approaches to Large Vision-Language and Foundation Models (2025)](https://www.preprints.org/manuscript/202509.2051/v1)
- [A Deep Dive into Generic Object Tracking: A Survey](https://arxiv.org/html/2507.23251)
- [Tracking-by-detection in Multi-object Tracking: Survey](https://arxiv.org/html/2609.08265)
- [Awesome-Object-Tracking](https://github.com/rahulrj/Awesome-Object-Tracking)
- [MMOT benchmark (NeurIPS 2025)](https://proceedings.neurips.cc/paper_files/paper/2025/file/d6658d9519987df7b03bb2190863f7ce-Paper-Datasets_and_Benchmarks_Track.pdf)
