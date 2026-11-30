# $\color{#00c853}{\text{Kalman Filter ခွဲခြမ်းစိတ်ဖြာမှု}}$

ဒီဖိုင်က AI model မတွဲခင် tracker component အဖြစ် Kalman Filter ကို စမ်းသပ်ထားတဲ့ မှတ်တမ်းပါ။ ရလဒ်အားလုံးက `./kalman_filter_testing/results/` ထဲက ဖိုင်တွေကနေ ယူထားတာ။

- ဖိုင်: `./README/00_all_tracker_benchmark.md`
- ဆက်စပ်: `./tracker_list.md`, `./kalman_filter_testing/scripts/kalman.py`, `./kalman_filter_testing/scripts/tune_qr.py`
- သင်ခန်းစာ: `./README/02_kalman_filter_lesson_01.md`, `./README/03_kalman_filter_lesson_02.md`

## $\color{red}{\text{ရည်ရွယ်ချက်}}$

- Kalman Filter က raw detection ထက် ground truth ကို ပိုနီးစပ်ရေး တိုင်းတာဖို့။
- Detection ပျောက်တဲ့ occlusion အခြေအနေမှာ P နဲ့ အမှား ဘယ်လိုပြောင်းလဲလဲ ကြည့်ဖို့။
- q နဲ့ r ကို ပြောင်းတဲ့အခါ ချောမွေ့မှုနဲ့ တုံ့ပြန်မှု ဘယ်လို ညှိရလဲ ဆိုတာ ရှာဖို့။
- နောက်မှာ SORT နဲ့ တွဲမယ့် AI-insertion point တွေကို မှတ်ထားဖို့။

## $\color{red}{\text{ပတ်ဝန်းကျင် ပြင်ဆင်ခြင်းနှင့် Run နည်း}}$

`./kalman_filter_testing/.venv` ကို သုံးတယ်။ လက်ရှိ script တွေက pure Python ဖြစ်လို့ package ထပ်မလိုသေးဘူး။ SORT မှာ လိုအပ်ရင် venv ထဲမှာပဲ install လုပ်ပါ။

```bash
cd "~/Desktop/Yu Y's Bookshelf/tracking_analysis"
# create or source virtual env
python3 -m venv kalman_filter_testing/.venv
source kalman_filter_testing/.venv/bin/activate
export PYTHONPATH=""
```

```bash
cd "~/Desktop/Yu Y's Bookshelf/tracking_analysis"
# CLI
source kalman_filter_testing/.venv/bin/activate
export PYTHONPATH=""
python3 kalman_filter_testing/scripts/clear_outputs_directory.py
python3 kalman_filter_testing/scripts/kalman.py
python3 kalman_filter_testing/scripts/tune_qr.py
# deactivate
deactivate
```

`./kalman_filter_testing/scripts/clear_outputs_directory.py` ကို ပထမဆုံး run ပြီးမှ ကျန် script တွေကို run ပါ။ ဒါက `./kalman_filter_testing/results/` ထဲက အဟောင်း ရလဒ်တွေကို ရှင်းပေးတယ်။

## $\color{red}{\text{ဒေတာ ထုတ်လုပ်ပုံနှင့် မျှတမှု ပြင်ဆင်ချက်}}$

- Frame ၂၀၊ dt = 1၊ seed = 42၊ measurement sigma = 1.0။
- State `[cx, cy, vx, vy]`, `P0 = diag(1, 1, 10, 10)`, `q = 0.01`, `r = 1` က default။
- Occlusion က frame 10 ကနေ 14 အထိ detection မပေးတာ။

မူလ `make_data()` မှာ gap frame တွေက noise draw ကို ကျော်လိုက်တော့ random stream ရွေ့သွားပြီး frame 11 ကနေ truth ကိုယ်တိုင် ပြောင်းသွားတယ်။ အခုတော့ truth နဲ့ measurement အပြည့်အစုံကို seed တစ်ခုတည်းနဲ့ ထုတ်ပြီးမှ gap ကို mask လုပ်တယ်။ စစ်ဆေးချက် — normal နဲ့ gap ရဲ့ truth တူညီပြီး frame 10 မှ 14 အပြင်ဘက်က measurement တွေ bit-for-bit တူညီတယ်။

Baseline နှစ်ခုလည်း ပြင်ထားတယ် — `Naive` က နောက်ဆုံး detection ကိုပဲ ပြန်သုံးပြီး `ConstVel` က နောက်ဆုံး detection နှစ်ခုကနေ ခန့်မှန်းတယ်။ နှစ်ခုလုံး KF ရဲ့ ခန့်မှန်းချက် မသုံးတော့ဘူး။

## $\color{red}{\text{ရလဒ်များ}}$

### $\color{cyan}{\text{ပုံမှန် အခြေအနေနှင့် Occlusion}}$

RMSE ကို ground truth နဲ့ တိုက်စစ်ပြီး `./kalman_filter_testing/results/kalman_summary.txt` ထဲ မှတ်ထားတယ်။

| အခြေအနေ | Kalman | Naive | ConstVel |
|---|---|---|---|
| Normal, ၂၀ frame လုံး detection ရ | 0.479117 | 1.106348 | 2.825710 |
| Occlusion, frame 10-14 detection မရ | 0.566479 | 2.513495 | 4.243815 |

KF က နှစ်ခုလုံးမှာ အကောင်းဆုံး။ Occlusion မှာ baseline နှစ်ခုလုံး ပိုဆိုးသွားပြီး KF က 0.566479 ပဲ ရောက်တယ် — detection မရတဲ့အခါ prediction က အလုပ်လုပ်တယ်ဆိုတာ ဒီကနေ မြင်ရတယ်။

### $\color{cyan}{\text{Occlusion အတွင်း P နှင့် အမှား}}$

`./kalman_filter_testing/results/kalman_trace.csv` ကနေ ယူထားတာ။

| Frame | Detection | P-pred 0 0 | K 0 0 | အမှား |
|---|---|---|---|---|
| 9 | ရှိ | 0.637990 | 0.389496 | 0.226487 |
| 10 | မရှိ | 0.604240 | — | 0.302018 |
| 11 | မရှိ | 0.921748 | — | 0.421023 |
| 12 | မရှိ | 1.362019 | — | 0.562673 |
| 13 | မရှိ | 1.945054 | — | 0.719242 |
| 14 | မရှိ | 2.690852 | — | 0.773753 |
| 15 | ပြန်ရှိ | 3.619413 | 0.783522 | 0.849196 |
| 16 | ရှိ | 1.052692 | 0.512835 | 0.605908 |

Detection မရှိတဲ့ frame တွေမှာ update မလုပ်လို့ K မရှိဘူး။ Predict တိုင်း P တက်တယ် — 0.604240 ကနေ 3.619413 အထိ။ Detection ပြန်ရတာနဲ့ K ပြန်ပေါ်ပြီး P ပြန်ကျတယ်။ ဒါက Lesson 1 က `P = (I - K H) P-` နဲ့ ကိုက်ညီတယ်။

### $\color{cyan}{\text{q နဲ့ r ပြောင်းလဲမှု}}$

`./kalman_filter_testing/results/qr_sweep.csv` ထဲမှာ combination ၁၆ ခု အပြည့်ရှိတယ်။ ရွေးချယ်ထားတာ —

| q | r | RMSE normal | RMSE gap | mean K 0 0 | jitter |
|---|---|---|---|---|---|
| 0.001 | 0.25 | 0.471097 | 0.547234 | 0.452405 | 0.475646 |
| 0.001 | 25.0 | 0.436518 | 0.620155 | 0.291531 | 0.306866 |
| 0.01 | 1.0 | 0.479117 | 0.566480 | 0.462570 | 0.488140 |
| 0.1 | 25.0 | 0.421064 | 0.580458 | 0.352654 | 0.374116 |
| 1.0 | 0.25 | 0.862919 | 3.258500 | 0.863180 | 1.223964 |

- Normal RMSE အကောင်းဆုံးက `q = 0.1, r = 25` (0.421064)။
- Gap RMSE အကောင်းဆုံးက `q = 0.001, r = 0.25` (0.547234)။
- Jitter အနည်းဆုံးက `q = 0.001, r = 25` (0.306866) ဖြစ်ပြီး gap RMSE 0.620155 နဲ့ ပိုဆိုးတယ်။
- Normal RMSE အဆိုးဆုံးက `q = 1.0, r = 0.25` (0.862919)။ q ကြီးရင် K ကြီးပြီး ဆူညံတဲ့ measurement ကို အလွန်ယုံတယ်။

**အဓိပ္ပာယ်** — r ကြီးလို့ K သေးသွားရင် ရလဒ် ချောမွေ့ပေမယ့် detection ပြန်ရောက်တဲ့အခါ နောက်ကျတယ်။ q ကြီးရင် မြန်မြန် တုံ့ပြန်ပေမယ့် occlusion မှာ အမှား ကြီးတယ်။ တစ်ခုတည်းသော အကောင်းဆုံး q နဲ့ r မရှိဘူး။ SORT မှာ ဒီ ညှိယူမှုကို association threshold နဲ့ တွဲကြည့်ရမယ်။

## $\color{red}{\text{AI ထည့်သွင်းနိုင်သော နေရာများ}}$

- **Detector** — လက်ရှိ `./kalman_filter_testing/scripts/kalman.py` ထဲက synthetic measurement `z` နေရာမှာ တကယ့် detector output ထည့်လို့ရတယ်။
- **Motion model** — `F` နဲ့ `Q` ကို ပြောင်းလို့ရတယ် (constant velocity ကနေ constant acceleration သို့)။
- **Update policy** — `K` တွက်တဲ့ နေရာမှာ gating ဒါမှမဟုတ် adaptive r ထည့်လို့ရတယ်။
- **Association** — ဒီမှာ single target ဖြစ်လို့ မရှိသေးဘူး။ SORT မှာ IoU matrix နဲ့ Hungarian assignment အဖြစ် ထည့်မယ်။
- **ReID feature** — DeepSORT မှာ appearance descriptor အဖြစ် နောက်မှ ထည့်မယ်။

## $\color{red}{\text{SORT ခွဲခြမ်းစိတ်ဖြာမှု}}$

ဒီအပိုင်းက Kalman Filter ကို association နဲ့ track lifecycle နဲ့ တွဲပြီး စမ်းထားတာပါ။ အသေးစိတ် အဆင့်ဆင့် ပြန်ကြည့်ချင်ရင် `./README/05_sort_analysis_report.md` ကို ဖတ်ပါ။

- ဖိုင်: `./README/00_all_tracker_benchmark.md`
- Script: `./sort_testing/scripts/make_detections.py`, `./sort_testing/scripts/sort_associate.py`, `./sort_testing/scripts/sort_track.py`, `./sort_testing/scripts/sort_runner.py`, `./sort_testing/scripts/sort_baseline.py`, `./sort_testing/scripts/sort_metrics.py`, `./sort_testing/scripts/sort_sweep.py`
- ရလဒ်: `./sort_testing/results/`

### $\color{cyan}{\text{ရည်ရွယ်ချက်}}$

- KF တစ်ခုတည်းကနေ SORT (prediction → association → update) သို့ တိုးချဲ့ဖို့။
- Detection တစ်စုတည်းကို KF, SORT, no-KF baseline တွေကို အတူတူ ကျွေးပြီး KF ရဲ့ အကျိုးကို ခွဲထုတ်ဖို့။
- `min_iou`, `max_age`, `q` နဲ့ `r` ပြောင်းလဲမှုက RMSE, ID switch, false track တွေကို ဘယ်လိုသက်ရောက်လဲ ရှာဖို့။

### $\color{cyan}{\text{ဒေတာနှင့် Run နည်း}}$

Frame ၃၀၊ seed 42, measurement sigma 1.5။ Target A က `(5,5)` ကနေ velocity `(0.8,0.3)`၊ target B က `(25,12)` ကနေ `(-0.5,0.6)`။ B က frame ၁၂–၁၆ မှာ detection မရှိဘူး။ Frame ၅ တိုင်းမှာ false positive တစ်ခု ပါတယ်။ `detections.csv` ထဲမှာ ground-truth ID မပါဘူး။ အဖြေကို `ground_truth.csv` မှာသာ သိမ်းတယ်။

```bash
cd "$HOME/Desktop/Yu Y's Bookshelf/tracking_analysis"
# create or source virtual env
python3 -m venv sort_testing/.venv
source sort_testing/.venv/bin/activate
export PYTHONPATH=""
```

```bash
# CLI
python3 sort_testing/scripts/clear_outputs_directory.py
python3 sort_testing/scripts/make_detections.py
python3 sort_testing/scripts/sort_associate.py
python3 sort_testing/scripts/sort_track.py
python3 sort_testing/scripts/sort_runner.py
python3 sort_testing/scripts/sort_baseline.py
python3 sort_testing/scripts/sort_metrics.py sort_testing/results/tracks.csv sort_testing/results/sort_summary.txt
python3 sort_testing/scripts/sort_metrics.py sort_testing/results/baseline_tracks.csv sort_testing/results/baseline_summary.txt
python3 sort_testing/scripts/sort_sweep.py
deactivate
```

### $\color{cyan}{\text{KF SORT နှင့် no-KF baseline}}$

| အခြေအနေ | KF SORT | No-KF baseline |
|---|---|---|
| RMSE (output အားလုံး) | 1.251769 | 2.102751 |
| RMSE (detection ရှိတဲ့ frame ပဲ) | 1.257362 | 2.000927 |
| ID switch | 0 | 2 |
| False track | 0 | 6 |
| နောက်ဆုံး mapping | A→1, B→2 | A→8, B→2 |

`tracks.csv` မှာ ID ၂ ရဲ့ နေရာ — frame ၁၁ မှာ `(20.82,17.33)`, frame ၁၆ မှာ `(18.64,20.39)`, frame ၁၇ မှာ `(17.99,20.76)`။ Baseline မှာတော့ frame ၁၁ နဲ့ ၁၆ နှစ်ခုလုံး `(20.97,18.72)` တူနေတယ် — နောက်ဆုံး detection ကိုပဲ ကိုင်ထားလို့ဖြစ်တယ်။ ဒါက prediction ရဲ့ အကျိုးကို ပြတယ်။

### $\color{cyan}{\text{Parameter sweep}}$

`./sort_testing/results/sweep.csv` ထဲမှာ configuration ၁၁ ခု အပြည့်ရှိတယ်။

| config | RMSE all | RMSE detected | IDsw | false | match rate |
|---|---|---|---|---|---|
| default (iou .3, age 5, q .01, r 1) | 1.251769 | 1.257362 | 0 | 0 | 0.9000 |
| min_iou=0.1 | 1.089028 | 1.118399 | 0 | 0 | 0.9000 |
| min_iou=0.5 | 3.370909 | 3.164996 | 2 | 8 | 0.3000 |
| max_age=1 | 1.296560 | 1.300532 | 1 | 0 | 0.7833 |
| max_age=3 | 1.291576 | 1.300532 | 1 | 0 | 0.8167 |
| max_age=10 | 1.251769 | 1.257362 | 0 | 0 | 0.9000 |
| q=0.001 r=1 | 1.081727 | 1.066791 | 0 | 0 | 0.9000 |
| q=0.1 r=1 | 1.584980 | 1.598248 | 0 | 0 | 0.9000 |
| q=0.001 r=25 | 1.327176 | 1.192179 | 0 | 0 | 0.9000 |
| q=0.01 r=25 | 1.286264 | 1.151412 | 0 | 0 | 0.9000 |
| q=0.1 r=25 | 1.204553 | 1.125632 | 0 | 0 | 0.9000 |

- `min_iou=0.1` က RMSE ကို 1.089028 အထိ လျှော့ပေမယ့် ID switch နဲ့ false track မရှိဘူး။
- `min_iou=0.5` က အလွန်တင်းလို့ output ၂၆ ကြောင်းပဲ ထွက်ပြီး IDsw ၂, false track ၈ ဖြစ်တယ်။
- `max_age=5` က ၅-frame gap အတွက် လုံလောက်တယ်။ ၁ သို့ ၃ ဆို switch ဖြစ်တယ်၊ ၁၀ က ၅ နဲ့ အတူတူ။
- `q=0.001, r=1` က အကောင်းဆုံး (all 1.081727, detected 1.066791)။ `q=0.1` က noise ကို အလွန်ယုံတယ်။
- `r=25` က detected-frame RMSE ကို ကောင်းစေပေမယ့် occlusion အတွင်းက နောက်ကျလို့ all-row RMSE ပိုဆိုးတယ်။ Kalman sweep က တွေ့ခဲ့တဲ့ ညှိယူမှုနဲ့ အတူတူ။

### $\color{cyan}{\text{AI ထည့်သွင်းနိုင်သော နေရာများ}}$

- **Detector** — `./sort_testing/results/detections.csv` နေရာမှာ တကယ့် YOLO / YOLOX output ထည့်လို့ရတယ်။
- **Association** — `./sort_testing/scripts/sort_associate.py` ထဲက IoU cost ကို ReID similarity နဲ့ လဲလို့ရတယ်။
- **Motion model** — `./sort_testing/scripts/sort_track.py` ထဲက `TrackKF` ကို constant acceleration သို့ ပြောင်းလို့ရတယ်။
- **Update policy** — `min_iou` gate နဲ့ `max_age` ကို adaptive လုပ်လို့ရတယ်။
- **ReID feature** — DeepSORT မှာ appearance descriptor အဖြစ် နောက်မှ ထည့်မယ်။

### $\color{red}{\text{နောက်တစ်ဆင့်}}$

`./tracker_list.md` အတိုင်း နောက်တစ်ခုက ByteTrack။ Detection တစ်စုတည်းကိုပဲ ကျွေးရမယ်။ `min_iou=0.1` နဲ့ `q=0.001, r=1` ပေါင်းထားတဲ့ configuration ကို မ run ရသေးဘူး — future work အဖြစ် မှတ်ထားပါ။ HOTA, IDF1, MOTA စတဲ့ MOT metric အပြည့်အစုံလည်း လိုသေးတယ်။

## $\color{red}{\text{References}}$

References:

- `./kalman_filter_testing/scripts/kalman.py`
- `./kalman_filter_testing/scripts/tune_qr.py`
- `./kalman_filter_testing/scripts/clear_outputs_directory.py`
- `./kalman_filter_testing/results/kalman_summary.txt`
- `./kalman_filter_testing/results/kalman_trace.csv`
- `./kalman_filter_testing/results/qr_sweep.csv`
- `./sort_testing/scripts/make_detections.py`
- `./sort_testing/scripts/sort_associate.py`
- `./sort_testing/scripts/sort_track.py`
- `./sort_testing/scripts/sort_runner.py`
- `./sort_testing/scripts/sort_baseline.py`
- `./sort_testing/scripts/sort_metrics.py`
- `./sort_testing/scripts/sort_sweep.py`
- `./sort_testing/results/tracks.csv`
- `./sort_testing/results/baseline_tracks.csv`
- `./sort_testing/results/sort_summary.txt`
- `./sort_testing/results/baseline_summary.txt`
- `./sort_testing/results/sweep.csv`
- `./sort_testing/results/sweep_summary.txt`
- `./README/05_sort_analysis_report.md`
- `./tracker_list.md`
- [Welch & Bishop, An Introduction to the Kalman Filter](https://www.cs.unc.edu/~welch/media/pdf/kalman_intro.pdf)
- [Bewley et al., Simple Online and Realtime Tracking](https://arxiv.org/abs/1602.00763)
