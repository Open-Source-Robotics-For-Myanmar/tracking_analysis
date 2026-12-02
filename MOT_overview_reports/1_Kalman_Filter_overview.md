# $\color{#00c853}{\text{Object Tracking နည်းပညာများ လေ့လာသုံးသပ်ချက်}}$

## $\color{red}{\text{၁။ Kalman Filter}}$

### $\color{cyan}{\text{၁.၁။ မိတ်ဆက်}}$

Kalman Filter သည် Dynamic System တစ်ခု၏ လက်ရှိအခြေအနေကို ခန့်မှန်းရန် အသုံးပြုသော State Estimation Algorithm တစ်ခုဖြစ်သည်။

Object Tracking တွင် Object တစ်ခု၏ Position နှင့် Velocity ကို ယခင်အခြေအနေများအပေါ် အခြေခံ၍ ခန့်မှန်းပေးနိုင်သည်။ ထို့အပြင် Detector မှ ရရှိလာသော Observation များနှင့် ခန့်မှန်းချက်ကို ပေါင်းစပ်ကာ ပိုမိုသင့်လျော်သော State ကို တွက်ချက်ပေးသည်။

Kalman Filter သည် Deep Learning Model သို့မဟုတ် Object Detector မဟုတ်ပါ။ ၎င်းသည် ရရှိထားသော Measurement များကို အသုံးပြုပြီး Object ၏ Movement ကို ခန့်မှန်းပေးသော Mathematical Algorithm ဖြစ်သည်။

### $\color{cyan}{\text{၁.၂။ State Representation}}$

State Representation ဆိုသည်မှာ ခြေရာခံနေသော Object တစ်ခု၏ အခြေအနေကို Mathematical Form ဖြင့် ဖော်ပြခြင်းဖြစ်သည်။

ရိုးရှင်းသော One-Dimensional Movement ဥပမာတွင် State Vector ကို အောက်ပါအတိုင်း သတ်မှတ်နိုင်သည်။

$$
\mathbf{x} =
\begin{bmatrix}
p\\
v
\end{bmatrix}
$$

- $p$ — Object ၏ Position
- $v$ — Object ၏ Velocity

ဤ State Vector တွင် Position နှင့် Velocity ကို သိမ်းဆည်းထားသည်။ Kalman Filter သည် ဤတန်ဖိုးများကို အသုံးပြုပြီး နောက်လာမည့်အချိန်တွင် Object ၏ Position ကို ခန့်မှန်းနိုင်သည်။

လက်တွေ့ Object Tracking တွင် State Vector သည် ပိုမိုရှုပ်ထွေးနိုင်သည်။ ဥပမာ SORT Algorithm တွင် Bounding Box ၏ Center Position, Area, Aspect Ratio နှင့် သက်ဆိုင်ရာ Velocity များကို အသုံးပြုသည်။

### $\color{cyan}{\text{၁.၃။ Prediction Step}}$

Prediction Step သည် ယခင် State နှင့် Movement Information များကို အသုံးပြုပြီး လက်ရှိအချိန်အတွက် State အသစ်ကို ကြိုတင်ခန့်မှန်းခြင်းဖြစ်သည်။

ရိုးရှင်းသော Constant Velocity Model တွင် Position ကို အောက်ပါ Equation ဖြင့် တွက်ချက်နိုင်သည်။

$$
p_{predicted}=p_{previous}+v\Delta t
$$

- $p_{previous}$ — ယခင် Position
- $v$ — Velocity
- $\Delta t$ — အချိန်ကာလအပြောင်းအလဲ

ဥပမာ -

- ယခင် Position = 100 pixels
- Velocity = 5 pixels per frame
- Time Interval = 1 frame

ထို့ကြောင့် -

$$
p_{predicted}=100+(5\times1)=105
$$

ခန့်မှန်းထားသော Position သည် 105 pixels ဖြစ်သည်။

Kalman Filter တွင် Prediction ကို State Transition Matrix ဖြင့်လည်း ဖော်ပြနိုင်သည်။

$$
\mathbf{x}_{k|k-1}=\mathbf{F}\mathbf{x}_{k-1|k-1}
$$

ဤနေရာတွင် $\mathbf{F}$ သည် State Transition Matrix ဖြစ်ပြီး State တစ်ခုမှ နောက် State တစ်ခုသို့ မည်သို့ပြောင်းလဲမည်ကို ဖော်ပြသည်။

Position နှင့် Velocity အတွက် Constant Velocity Model ကို အသုံးပြုပါက -

$$
\mathbf{F}=
\begin{bmatrix}
1 & \Delta t\\
0 & 1
\end{bmatrix}
$$

### $\color{cyan}{\text{၁.၄။ Observation နှင့် Measurement}}$

Observation ဆိုသည်မှာ Detector မှ ရရှိလာသော Object ၏ တိုင်းတာချက်ဖြစ်သည်။

ဥပမာ Camera မှ ရရှိလာသော Frame တစ်ခုကို Object Detector ဖြင့် စစ်ဆေးပြီး Object ၏ Position သို့မဟုတ် Bounding Box ကို ရရှိနိုင်သည်။

ဥပမာ -

- Predicted Position = 110 pixels
- Observed Position = 113 pixels

Prediction နှင့် Observation တို့သည် တိကျမှုတူညီမည်ဟု အာမခံမရပါ။ Prediction တွင် Movement Model ၏ အမှားရှိနိုင်ပြီး Detector ၏ Measurement တွင်လည်း Noise ပါဝင်နိုင်သည်။

ထို့ကြောင့် Kalman Filter သည် Prediction နှင့် Observation ကို ပေါင်းစပ်ပြီး State အသစ်ကို တွက်ချက်သည်။

### $\color{cyan}{\text{၁.၅။ Update Step}}$

Update Step သည် Detector မှ ရရှိလာသော Observation ကို အသုံးပြုပြီး Prediction ကို ပြင်ဆင်သည့်အဆင့်ဖြစ်သည်။

ရိုးရှင်းသော ဥပမာအနေဖြင့် Prediction ကို 75% နှင့် Observation ကို 25% ယုံကြည်သည်ဟု ယူဆပါက -

$$
p_{updated}=(110\times0.75)+(113\times0.25)
$$

$$
p_{updated}=110.75
$$

ထို့ကြောင့် Updated Position သည် 110.75 pixels ဖြစ်သည်။

သို့သော် 75% နှင့် 25% သည် ရှင်းပြရန်အတွက်သာ အသုံးပြုထားသော ဥပမာတန်ဖိုးများဖြစ်သည်။ လက်တွေ့ Kalman Filter တွင် ထို Weight များကို ပုံသေသတ်မှတ်ထားခြင်းမဟုတ်ဘဲ Kalman Gain ကို အသုံးပြုပြီး တွက်ချက်သည်။

### $\color{cyan}{\text{၁.၆။ Kalman Gain}}$

Kalman Gain သည် Prediction နှင့် Observation တို့အကြား မည်သည့်ဘက်ကို မည်မျှယုံကြည်ရမည်ကို သတ်မှတ်ပေးသော တန်ဖိုးဖြစ်သည်။

၎င်းသည် Observation အသစ်ရရှိလာသောအခါ Prediction ကို မည်မျှပြင်ဆင်မည်ကို ဆုံးဖြတ်ပေးသည်။

ရိုးရှင်းသော Position Estimation တွင် -

$$
p_{updated}=p_{predicted}
+K(p_{observed}-p_{predicted})
$$

ဤနေရာတွင် $K$ သည် Kalman Gain ဖြစ်သည်။

ဥပမာ -

- Prediction = 110 pixels
- Observation = 113 pixels
- Kalman Gain = 0.25

$$
p_{updated}=110+0.25(113-110)
$$

$$
p_{updated}=110.75
$$

Kalman Gain မြင့်ပါက Observation ၏ သက်ရောက်မှု ပိုများပြီး Kalman Gain နိမ့်ပါက Prediction ၏ သက်ရောက်မှု ပိုများသည်။

Kalman Gain ကို Prediction Uncertainty နှင့် Measurement Noise တို့အပေါ် အခြေခံ၍ တွက်ချက်သည်။

$$
\mathbf{K}_k=
\mathbf{P}_{k|k-1}\mathbf{H}^{T}
\left(
\mathbf{H}\mathbf{P}_{k|k-1}\mathbf{H}^{T}
+\mathbf{R}
\right)^{-1}
$$

- $\mathbf{P}$ — State Estimate ၏ Covariance Matrix
- $\mathbf{H}$ — State နှင့် Measurement တို့အကြား ဆက်စပ်မှုကို ဖော်ပြသော Measurement Matrix
- $\mathbf{R}$ — Measurement Noise Covariance
- $\mathbf{K}$ — Kalman Gain

### $\color{cyan}{\text{၁.၇။ Covariance နှင့် Uncertainty}}$

Covariance Matrix သည် State Estimate ၏ Uncertainty ကို ဖော်ပြသည်။

Object ၏ Movement ကို ခန့်မှန်းရာတွင် အမြဲတမ်း တိကျမှုရှိမည်မဟုတ်ပါ။ ဥပမာ Object သည် ရုတ်တရက် အရှိန်ပြောင်းခြင်း၊ လမ်းကြောင်းပြောင်းခြင်း သို့မဟုတ် အခြားအရာတစ်ခုနောက်တွင် ခေတ္တကွယ်ပျောက်ခြင်းတို့ ဖြစ်နိုင်သည်။

Measurement မရရှိသည့်အချိန်တွင် Kalman Filter သည် Prediction ကို ဆက်လက်လုပ်ဆောင်နိုင်သော်လည်း Uncertainty သည် ယေဘုယျအားဖြင့် တိုးလာသည်။

Uncertainty မြင့်လာခြင်းသည် Kalman Gain တွက်ချက်မှုကိုလည်း သက်ရောက်စေသည်။ Prediction သည် မသေချာမှုများလာပါက ပိုမိုယုံကြည်ရသော Observation အသစ်အပေါ် ပိုမိုအားထားနိုင်သည်။

### $\color{cyan}{\text{၁.၈။ Object ပျောက်ကွယ်သွားသည့်အခါ လုပ်ဆောင်ပုံ}}$

Object တစ်ခုသည် အခြားအရာဝတ္ထုတစ်ခုနောက်တွင် ခေတ္တကွယ်ပျောက်သွားပါက Detector မှ Observation အသစ် မရရှိနိုင်ပါ။

ထိုအခြေအနေတွင် -

1. Kalman Filter သည် ယခင် State ကို အသုံးပြုပြီး Prediction ဆက်လုပ်သည်။
2. Observation မရှိသည့်အတွက် ပုံမှန် Measurement Update ကို မလုပ်ဆောင်နိုင်ပါ။
3. Prediction Uncertainty သည် ယေဘုယျအားဖြင့် တိုးလာသည်။
4. Object ပြန်ပေါ်လာပြီး Observation ရရှိသည့်အခါ State ကို ပြန်လည်ပြင်ဆင်နိုင်သည်။

သို့သော် Kalman Filter ၏ Prediction သည် အမြဲတမ်းမှန်ကန်မည်ဟု အာမခံမရပါ။ Object ၏ Movement သည် ယခင် Model နှင့် မကိုက်ညီပါက ခန့်မှန်းချက် တဖြည်းဖြည်းလွဲချော်နိုင်သည်။

### $\color{cyan}{\text{၁.၉။ အားသာချက်များ}}$

- Real-time Tracking အတွက် တွက်ချက်မှုမြန်ဆန်သည်။
- Position နှင့် Velocity ကို ခန့်မှန်းနိုင်သည်။
- Measurement Noise ကို ထည့်သွင်းစဉ်းစားနိုင်သည်။
- Observation မရရှိသည့်အချိန်တွင်လည်း Prediction ဆက်လုပ်နိုင်သည်။
- SORT ကဲ့သို့သော Tracking Algorithm များတွင် အသုံးပြုနိုင်သည်။

### $\color{cyan}{\text{၁.၁၀။ ကန့်သတ်ချက်များ}}$

- Movement Model ၏ ယူဆချက်များအပေါ် မူတည်သည်။
- ရုတ်တရက် လမ်းကြောင်းပြောင်းလဲမှုများတွင် Prediction မှားနိုင်သည်။
- Observation မရရှိသည့်အချိန် ကြာလာပါက Uncertainty တိုးလာနိုင်သည်။
- ပုံမှန် Kalman Filter သည် Linear System ကို အခြေခံထားသည်။
- Object ၏ Visual Appearance ကို နားလည်ခြင်း သို့မဟုတ် Identity ကို ခွဲခြားသတ်မှတ်ခြင်း မလုပ်ဆောင်နိုင်ပါ။

### $\color{cyan}{\text{၁.၁၁။ Object Tracking တွင် အသုံးပြုပုံ}}$

Kalman Filter သည် Multi-Object Tracking Algorithm တစ်ခုလုံး မဟုတ်ပါ။ ၎င်းသည် Tracking System အတွင်း Object ၏ Movement နှင့် Position ကို ခန့်မှန်းပေးသည့် အစိတ်အပိုင်းတစ်ခုဖြစ်သည်။

ဥပမာ SORT Algorithm တွင် -

- Kalman Filter သည် Object ၏ နောက်တစ်ဆင့် Position ကို ခန့်မှန်းသည်။
- IoU သည် Predicted Bounding Box နှင့် Detected Bounding Box တို့၏ Overlap ကို တိုင်းတာသည်။
- Hungarian Algorithm သည် Detection များနှင့် ရှိပြီးသား Tracks များကို တွဲဖက်ပေးသည်။

ထို့ကြောင့် Kalman Filter သည် Object Tracking System ၏ Motion Estimation အပိုင်းတွင် အရေးပါသော အခန်းကဏ္ဍမှ ပါဝင်သည်။

### $\color{cyan}{\text{၁.၁၂။ အကျဉ်းချုပ်}}$

Kalman Filter သည် ယခင် State ကို အသုံးပြုပြီး Object ၏ နောက်လာမည့် State ကို Prediction လုပ်ကာ Detector မှ ရရှိလာသော Observation နှင့် ပေါင်းစပ်ပြီး Estimate အသစ်ကို တွက်ချက်ပေးသော Algorithm ဖြစ်သည်။

၎င်း၏ အဓိကလုပ်ဆောင်ချက်များမှာ State Representation, Prediction, Measurement Update, Covariance Estimation နှင့် Kalman Gain Calculation တို့ဖြစ်သည်။

**Category:** State Estimation Algorithm

**AI Dependency:** Kalman Filter ကိုယ်တိုင်တွင် AI Model မလိုအပ်ပါ။ သို့သော် AI-based Object Detector မှ ထုတ်ပေးသော Detection များနှင့် ပေါင်းစပ်အသုံးပြုနိုင်သည်။

**အသုံးပြုမှု:** Object Position Estimation နှင့် Motion Prediction

**Suggested Repository Path:** `over_reports/Kalman_Filter_overview.md`

## $\color{red}{\text{References}}$

1. Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems.* Journal of Basic Engineering. https://doi.org/10.1115/1.3662552
2. Welch, G., & Bishop, G. *An Introduction to the Kalman Filter.* University of North Carolina at Chapel Hill. https://www.cs.unc.edu/~welch/media/pdf/kalman_intro.pdf
3. Bewley, A., et al. (2016). *Simple Online and Realtime Tracking.* IEEE International Conference on Image Processing. https://arxiv.org/abs/1602.00763