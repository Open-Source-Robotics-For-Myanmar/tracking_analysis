# $\color{#00c853}{\text{Kalman Filter ခွဲခြမ်းစိတ်ဖြာမှု အစီရင်ခံစာ}}$

ဒါက လုပ်ခဲ့တဲ့ အဆင့်တွေကို အစဉ်လိုက် ပြန်ကြည့်ဖို့ အတိုကောက် အစီရင်ခံစာပါ။ အသေးစိတ် ကိန်းဂဏန်းနဲ့ ဇယားတွေက `./README/00_all_tracker_benchmark.md` မှာ ရှိတယ်။

- ဖိုင်: `./README/04_kalman_filter_analysis_report.md`
- Script: `./kalman_filter_testing/scripts/kalman.py`, `./kalman_filter_testing/scripts/tune_qr.py`
- ရလဒ်: `./kalman_filter_testing/results/`

## $\color{red}{\text{အဆင့် ၁ — သင်ခန်းစာနှင့် စည်းမျဉ်း ဖတ်ခြင်း}}$

- `./README/02_kalman_filter_lesson_01.md` က state, F, H, P0, Q, R နဲ့ predict/update ကို သင်ပေးတယ်။
- `./README/03_kalman_filter_lesson_02.md` က frame 5 ဆက်တိုက် လက်တွေ့ တွက်နည်း။
- Markdown စည်းမျဉ်းကို `./.rom_dynamics_rules/04_AGENTS_for_md.md` ကနေ ယူထားတယ်။

## $\color{red}{\text{အဆင့် ၂ — KF ကို ကုဒ်အဖြစ် ရေးခြင်း}}$

- `./kalman_filter_testing/scripts/kalman.py` ထဲမှာ `predict()` က `x = F x`, `P = F P F^T + Q` နဲ့ `update()` က `K = P H^T S inverse`, `P = (I - K H) P` ကို လုပ်တယ်။
- စစ်ဆေးချက် — frame 1 မှာ `P-[0,0] = 11.0025`, `K[0,0] = 0.916684` ဆိုတာ သင်ခန်းစာရဲ့ အဖြေနဲ့ ကိုက်တယ်။

## $\color{red}{\text{အဆင့် ၃ — ဒေတာ ထုတ်လုပ်ခြင်း}}$

- Frame ၂၀၊ dt = 1၊ seed = 42၊ measurement sigma = 1.0။ Ground truth ကို constant velocity + လေ့လာမှုဆိုင်ရာ noise နဲ့ ဖန်တီးတယ်။
- Detection တိုင်းမှာ တိုင်းတာမှု ရှိတဲ့ normal run နဲ့ frame 10-14 မှာ detection မရှိတဲ့ gap run ဆိုပြီး နှစ်မျိုး ပြင်ဆင်တယ်။

## $\color{red}{\text{အဆင့် ၄ — Normal experiment}}$

- Detection ၂၀ လုံးရှိတဲ့အခါ RMSE — Kalman 0.479117, Naive 1.106348, ConstVel 2.825710။
- KF က two baseline ထက် သိသိသာသာ နီးတယ်။

## $\color{red}{\text{အဆင့် ၅ — Occlusion experiment}}$

- Frame 10-14 မှာ detection ဖယ်ထားတယ်။ Update မလုပ်ရလို့ K မရှိဘဲ predict ပဲ ဆက်လုပ်တယ်။
- `P-pred 0 0` က 0.604240 ကနေ 3.619413 အထိ တက်ပြီး detection ပြန်ရောက်တာနဲ့ 1.052692 ပြန်ကျတယ်။
- RMSE — Kalman 0.566479, Naive 2.513495, ConstVel 4.243815။

## $\color{red}{\text{အဆင့် ၆ — မျှတမှု ပြင်ဆင်ချက်}}$

- မူလ `make_data()` က gap frame မှာ noise draw ကို ကျော်လို့ random stream ရွေ့သွားပြီး frame 11 ကနေ truth ပါ ပြောင်းသွားတယ်။
- အခု full truth နဲ့ measurement ကို seed တစ်ခုတည်းနဲ့ ထုတ်ပြီးမှ gap ကို mask လုပ်တယ်။
- စစ်ဆေးချက် — truth တူညီတယ်၊ frame 10-14 အပြင်ဘက် measurement တူညီတယ်၊ mask လုပ်ထားတာက 10-14 အတိအကျ။

## $\color{red}{\text{အဆင့် ၇ — Baseline ပြင်ဆင်ချက်}}$

- `Naive` က KF estimate ကို အရန်သုံးနေတာကို ဖယ်ပြီး နောက်ဆုံး detection ကိုပဲ သုံးတယ်။
- `ConstVel` လည်း နောက်ဆုံး detection နှစ်ခုကနေပဲ ခန့်မှန်းတယ်။ Detection မရှိသေးရင် RMSE ထဲ အရေတွက်မပါဘူး။

## $\color{red}{\text{အဆင့် ၈ — q နဲ့ r sweep}}$

- `./kalman_filter_testing/scripts/tune_qr.py` က q ၄ တန်ဖိုးနဲ့ r ၄ တန်ဖိုး ပေါင်း ၁၆ ခုကို run ပြီး `./kalman_filter_testing/results/qr_sweep.csv` ထဲ ရေးတယ်။

| ရွေးချယ်ချက် | q | r | RMSE normal | RMSE gap | jitter |
|---|---|---|---|---|---|
| Normal အကောင်းဆုံး | 0.1 | 25.0 | 0.421064 | 0.580458 | 0.374116 |
| Gap အကောင်းဆုံး | 0.001 | 0.25 | 0.471097 | 0.547234 | 0.475646 |
| အချောဆုံး | 0.001 | 25.0 | 0.436518 | 0.620155 | 0.306866 |

- အဓိပ္ပာယ် — r ကြီးရင် ချောမွေ့ပေမယ့် နောက်ကျတယ်၊ q ကြီးရင် မြန်ပေမယ့် occlusion မှာ အမှားကြီးတယ်။

## $\color{red}{\text{အဆင့် ၉ — ရလဒ် မှတ်တမ်းတင်ခြင်း}}$

- `./README/00_all_tracker_benchmark.md` ထဲကို setup, run နည်း, ဇယား, q နဲ့ r ရဲ့ အဓိပ္ပာယ်, AI ထည့်သွင်းနိုင်တဲ့ နေရာတွေ ရေးထားတယ်။
- ဒီ အစီရင်ခံစာအတွက် entry ကို `./md_lists.md` ထဲ ထည့်ထားတယ်။
- Run လုပ်တဲ့ အစဉ် — clear outputs, kalman.py, tune_qr.py။ venv activate, `export PYTHONPATH=""`, deactivate အပါအဝင် အသေးစိတ်က benchmark ဖိုင်မှာ ရှိတယ်။

## $\color{red}{\text{အဆင့် ၁၀ — နောက်တစ်ဆင့်}}$

- `./tracker_list.md` အတိုင်း နောက်တစ်ခုက SORT။ Detection တစ်စုတည်းကို cache လုပ်ပြီး KF နဲ့ SORT ကို အတူတူ ကျွေးရမယ်။

## $\color{red}{\text{References}}$

References:

- `./README/00_all_tracker_benchmark.md`
- `./kalman_filter_testing/scripts/kalman.py`
- `./kalman_filter_testing/scripts/tune_qr.py`
- `./kalman_filter_testing/results/kalman_summary.txt`
- `./kalman_filter_testing/results/qr_sweep.csv`
- `./tracker_list.md`
