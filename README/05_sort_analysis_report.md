# $\color{#00c853}{\text{SORT ခွဲခြမ်းစိတ်ဖြာမှု အစီရင်ခံစာ}}$

ဒါက လုပ်ခဲ့တဲ့ အဆင့်တွေကို အစဉ်လိုက် ပြန်ကြည့်ဖို့ အတိုကောက် အစီရင်ခံစာပါ။ အသေးစိတ် ကိန်းဂဏန်းနဲ့ ဇယားတွေက `./README/00_all_tracker_benchmark.md` မှာ ရှိတယ်။

- ဖိုင်: `./README/05_sort_analysis_report.md`
- Script: `./sort_testing/scripts/make_detections.py`, `./sort_testing/scripts/sort_associate.py`, `./sort_testing/scripts/sort_track.py`, `./sort_testing/scripts/sort_runner.py`, `./sort_testing/scripts/sort_baseline.py`, `./sort_testing/scripts/sort_metrics.py`, `./sort_testing/scripts/sort_sweep.py`
- ရလဒ်: `./sort_testing/results/`

## $\color{red}{\text{Run နည်း}}$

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

## $\color{red}{\text{အဆင့် ၁ — သင်ခန်းစာနှင့် စည်းမျဉ်း ဖတ်ခြင်း}}$

- `./README/02_kalman_filter_lesson_01.md` က state, F, H, P, Q, R နဲ့ predict/update ကို သင်ပေးတယ်။
- `./README/03_kalman_filter_lesson_02.md` က frame ၅ ဆက်တိုက် လက်တွေ့ တွက်နည်း။
- `./README/04_kalman_filter_analysis_report.md` က KF ရဲ့ အပြီးသတ် အစီရင်ခံစာ။
- Markdown စည်းမျဉ်းကို `./.rom_dynamics_rules/04_AGENTS_for_md.md` ကနေ ယူထားတယ်။
- `./tracker_list.md` (lines 57–68) အရ KF ပြီးရင် SORT ဖြစ်တယ်။

## $\color{red}{\text{အဆင့် ၂ — Detection cache ဖန်တီးခြင်း}}$

- `./sort_testing/scripts/make_detections.py` က frame ၃၀, seed 42, measurement sigma 1.5 နဲ့ ဒေတာထုတ်တယ်။
- Target A က `(5,5)` ကနေ velocity `(0.8,0.3)`၊ target B က `(25,12)` ကနေ `(-0.5,0.6)`။
- B က frame ၁၂–၁၆ မှာ detection မရှိဘူး။ Frame ၅ တိုင်းမှာ false positive တစ်ခု ပါတယ်။
- Noise ကို gap frame တွေမှာပါ ဆွဲပြီးမှ mask လုပ်တယ်။ ဒါက KF မှာ တွေ့ခဲ့ရတဲ့ random stream ရွေ့တဲ့ bug ကို ရှောင်ဖို့။
- `detections.csv` မှာ ground-truth ID မပါဘူး။ `ground_truth.csv` က အဖြေသက်သက်။
- စစ်ဆေးချက် — detection ၆၁, truth ၆၀, gap detection ၆, gap ထဲက B truth ၅။

## $\color{red}{\text{အဆင့် ၃ — IoU နှင့် assignment ကို လက်တွေ့ တွက်ခြင်း}}$

- လက်တွေ့ ဥပမာ — box အားလုံး `w=h=6`၊ P1 `(2,0)`, P2 `(4,2)`, Z1 `(6,2)`, Z2 `(4,0)`။
- P1–Z1 က overlap `2x4=8`, union `64` ဖြစ်လို့ IoU `0.125`။ ကျန်သုံးခု `0.5` စီ။
- Direct assignment `0.125+0.5=0.625`, crossed assignment `0.5+0.5=1.0`။ Hungarian က crossed ကို ရွေးတယ်။
- Greedy က `0.5` ဆိုတဲ့ cell တွေမှာ tie ဖြစ်နေလို့ မှားနိုင်တယ်။ ဒါကြောင့် complete assignment ကို တိုက်စစ်ရတယ်။
- `./sort_testing/scripts/sort_associate.py` ထဲမှာ bitmask DP နဲ့ အကောင်းဆုံး တွဲပေးတယ်။ မူရင်း permutation နည်းကို `associate_brute` အမည်နဲ့ သင်ခန်းစာအတွက် ထားထားတယ်။
- စစ်ဆေးချက် — `direct=0.6250 cross=1.0000`, `matched [(0,1),(1,0)]`။

## $\color{red}{\text{အဆင့် ၄ — Track တစ်ခုချင်းစီအတွက် Kalman filter}}$

- `./sort_testing/scripts/sort_track.py` ထဲက `TrackKF` က state `[cx,cy,vx,vy]`, measurement `z=(cx,cy)`။
- `w,h` ကို filter ထဲ မထည့်ဘဲ နောက်ဆုံး detection ကနေ ယူတယ်။ ဒါက ရိုးရှင်းစေတဲ့ ရွေးချယ်ချက်။
- `Q` ရဲ့ နောက်ဆုံး row မှာ `0.5q` က vx column ထဲ ရောက်သွားပြီး matrix မညီတာ ပြင်ခဲ့ရတယ်။ မှန်တာက `[0,0.5q,0,q]`။
- စစ်ဆေးချက် — velocity `0.8` ထားပြီး update တစ်ခုလုပ်ပြီး predict ၆ ခေါက်မှာ cx က ၀.၈ စီတက်တယ်၊ `P[0][0]` တက်လိုက်ရီး၊ `hits=1`, `missed=0`။

## $\color{red}{\text{အဆင့် ၅ — Frame loop နှင့် track lifecycle}}$

- `./sort_testing/scripts/sort_runner.py` က frame တစ်ခုချင်းစီမှာ **predict ကို association မတိုင်ခင်** လုပ်တယ်။
- `min_iou=0.3` နဲ့ gate လုပ်ပြီး `min_hits=3` မှာ track ကို confirm, `max_age=5` မှာ ဖျက်တယ်။
- Output format က `frame,id,x,y,w,h,conf`။ Detection မရှိရင် prediction ကိုပဲ ရေးတယ်။
- `tracks.csv` မှာ ID ၁ နဲ့ ၂ ပဲပါတယ်၊ frame ၄–၃၀ အထိ အပေါက်မရှိဘူး။ B က gap ကို ဖြတ်ပြီး ID ၂ အတိုင်း ပြန်ရောက်တယ်။
- Frame ၈ မှာ B ရဲ့ IoU `0.299` ဖြစ်ပြီး gate အောက်ကျလို့ ယာယီ duplicate track ဖြစ်ခဲ့တယ်။ နောက် frame မှာ `0.906` နဲ့ ပြန်ဆုံတယ်။ ဒါက မှတ်ထားရမယ့် failure case။

## $\color{red}{\text{အဆင့် ၆ — No-KF baseline နှင့် နှိုင်းယှဉ်}}$

- `./sort_testing/scripts/sort_baseline.py` က detection တစ်စုတည်းကိုပဲ သုံးပြီး KF ဖယ်ထားတယ်။ Prediction မလုပ်ဘဲ နောက်ဆုံး box ကိုပဲ ကိုင်ထားတယ်။

| အခြေအနေ | KF SORT | No-KF baseline |
|---|---|---|
| RMSE (output အားလုံး) | 1.251769 | 2.102751 |
| RMSE (detection ရှိတဲ့ frame ပဲ) | 1.257362 | 2.000927 |
| ID switch | 0 | 2 |
| False track | 0 | 6 |

- ID ၂ ရဲ့ နေရာ — frame ၁၁ မှာ KF `(20.82,17.33)` / baseline `(20.97,18.72)`၊ frame ၁၆ မှာ KF `(18.64,20.39)` / baseline `(20.97,18.72)` တူနေတယ်၊ frame ၁၇ မှာ KF `(17.99,20.76)` / baseline `(17.93,20.69)`။
- အဓိပ္ပာယ် — baseline က occlusion အတွင်း ရပ်နေပြီး ပြန်ရောက်တဲ့အခါ ခုန်တယ်။ KF က ဆက်လက်ခန့်မှန်းလို့ အမှားနည်းတယ်။

## $\color{red}{\text{အဆင့် ၇ — ပြင်ဆင်ချက်များ}}$

- `associate()` မှာ detection က track ထက် နည်းရင် index လွန်တာ၊ တစ်စုံတူညီမှုအောက်ကျရင် အားလုံးပျက်တာ ဆိုတဲ့ ပြဿနာနှစ်ခု ရှိခဲ့တယ်။ `None` dummy candidate ထည့်ပြီး pair အလိုက် gate လုပ်ဖို့ ပြင်တယ်။
- Permutation နည်းက tentative track များလာရင် နှေးလို့ bitmask DP ကို ပြောင်းသုံးတယ်။
- Clear script က `results/` ထဲက ဖိုင်အားလုံးကို ဖျက်နေလို့ `detections.csv` ပါ ပျောက်နိုင်တယ်။ ဖျက်ရမယ့် ဖိုင်စာရင်းကိုသာ ဖျက်အောင် ပြင်တယ်။
- Baseline script မှာ output path က `tracks.csv` ကို ညွှန်းနေတာ၊ `t.kf.pos()` ကျန်နေတာ ပြင်တယ်။
- Metrics script ကို command-line ကနေ tracks file နဲ့ summary file ယူအောင် လုပ်တယ်။ References ထဲမှာလည်း တကယ့် input path ပြအောင် ပြင်တယ်။

## $\color{red}{\text{အဆင့် ၈ — Parameter sweep}}$

- `./sort_testing/scripts/sort_sweep.py` က configuration ၁၁ ခုကို detection တစ်စုတည်းနဲ့ run ပြီး `./sort_testing/results/sweep.csv` ထဲ ရေးတယ်။
- `min_iou=0.1` က RMSE 1.089028 အထိ လျှော့ပေမယ့် ID switch နဲ့ false track မရှိဘူး။
- `min_iou=0.5` က အလွန်တင်းလို့ output ၂၆ ကြောင်းပဲ ထွက်ပြီး IDsw ၂, false track ၈ ဖြစ်တယ်။
- `max_age=5` က ၅-frame gap အတွက် လုံလောက်တယ်။ ၁ သို့ ၃ ဆို switch ဖြစ်တယ်၊ ၁၀ က ၅ နဲ့ အတူတူ။
- `q=0.001, r=1` က အကောင်းဆုံး — all 1.081727, detected 1.066791။ `q=0.1` က 1.584980 အထိ ဆိုးတယ်။
- `r=25` က detected-frame RMSE ကို 1.125632 အထိ ကောင်းစေပေမယ့် all-row 1.204553 ဖြစ်ပြီး occlusion မှာ နောက်ကျတယ်။

## $\color{red}{\text{အဆင့် ၉ — ရလဒ် မှတ်တမ်းတင်ခြင်း}}$

- `./README/00_all_tracker_benchmark.md` ထဲကို setup, run နည်း, KF-vs-baseline ဇယား, sweep ဇယား, AI ထည့်သွင်းနိုင်တဲ့ နေရာတွေ ရေးထားတယ်။
- `./README.md`, `./md_lists.md`, `./tracker_list.md` တို့ကို လည်း ညီအောင် update လုပ်ထားတယ်။
- ဒီအစီရင်ခံစာအတွက် entry ကို `./md_lists.md` ထဲ ထည့်ထားတယ်။

## $\color{red}{\text{အဆင့် ၁၀ — နောက်တစ်ဆင့်}}$

- `./tracker_list.md` အတိုင်း နောက်တစ်ခုက ByteTrack။ Detection တစ်စုတည်းကိုပဲ ကျွေးရမယ်။
- `min_iou=0.1` နဲ့ `q=0.001, r=1` ပေါင်းထားတဲ့ configuration ကို မ run ရသေးဘူး — future work အဖြစ် မှတ်ထားပါ။
- HOTA, IDF1, MOTA စတဲ့ MOT metric အပြည့်အစုံလည်း လိုသေးတယ်။ လက်ရှိမှာ RMSE, IDsw, match rate, false track ပဲ တွက်ထားတယ်။

## $\color{red}{\text{References}}$

References:

- `./README/00_all_tracker_benchmark.md`
- `./tracker_list.md`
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
- [Bewley et al., Simple Online and Realtime Tracking](https://arxiv.org/abs/1602.00763)
