# $\color{#00c853}{\text{SORT (Simple Online and Realtime Tracking)}}$

**Repository-relative file path:** `overview_reports/2_SORT_overview.md`

## $\color{red}{\text{1. Introduction}}$

SORT (Simple Online and Realtime Tracking) သည် Multiple Object Tracking (MOT) algorithm တစ်ခုဖြစ်ပြီး video frames များအတွင်းရှိ object များကို frame တစ်ခုမှ နောက်တစ်ခုသို့ ဆက်လက်လိုက်လံမှတ်သားပေးသည်။

SORT သည် Tracking-by-Detection approach ကို အသုံးပြုသည်။ ထို့ကြောင့် object များကို ကိုယ်တိုင် detect လုပ်ခြင်းမဟုတ်ဘဲ YOLO ကဲ့သို့သော external object detector တစ်ခုမှ ရရှိလာသည့် bounding boxes များကို အသုံးပြု၍ object tracking နှင့် data association ကို လုပ်ဆောင်သည်။

SORT ၏ အဓိက components သုံးခုမှာ -

1. Kalman Filter
2. Intersection over Union (IoU)
3. Hungarian Algorithm

## $\color{red}{\text{2. Main Components}}$

### $\color{cyan}{\text{2.1 Kalman Filter}}$

Kalman Filter ကို ရှိပြီးသား track များ၏ နောက်လာမည့် frame တွင်ရှိနိုင်သည့် position နှင့် movement ကို ခန့်မှန်းရန် အသုံးပြုသည်။

SORT တွင် Kalman Filter သည် object တစ်ခု၏ bounding box state ကို ခန့်မှန်းပေးသည်။

ဥပမာ - Frame 1 တွင် လူတစ်ယောက်သည် position (100, 200) တွင် ရှိနေပါက ၎င်း၏ velocity နှင့် ယခင် movement ကို အခြေခံ၍ Frame 2 တွင် ရှိနိုင်သည့် position ကို ခန့်မှန်းပေးသည်။

Detection အသစ်ရရှိလာပါက Kalman Filter သည် observation နှင့် prediction ကို ပေါင်းစပ်၍ track state ကို update လုပ်သည်။

### $\color{cyan}{\text{2.2 Intersection over Union (IoU)}}$

IoU သည် bounding boxes နှစ်ခုအကြား overlap ဖြစ်မှုကို တိုင်းတာပေးသည့် metric ဖြစ်သည်။

SORT တွင် Kalman Filter မှ ခန့်မှန်းထားသော bounding box နှင့် object detector မှ ရရှိလာသော bounding box တို့အကြား overlap ဖြစ်မှုကို တွက်ချက်သည်။

IoU တန်ဖိုးသည် 0 မှ 1 အထိ ရှိနိုင်သည်။

- IoU = 0: Bounding boxes နှစ်ခုတွင် overlap မရှိပါ။
- IoU = 0.5: Bounding boxes နှစ်ခုတွင် overlap အချို့ရှိသည်။
- IoU = 1: Bounding boxes နှစ်ခုသည် အပြည့်အဝ ထပ်နေသည်။

**Formula:**

\[
IoU = \frac{Intersection\ Area}{Union\ Area}
\]

IoU တန်ဖိုး မြင့်လေလေ bounding boxes နှစ်ခု၏ overlap ပိုများလေလေ ဖြစ်သည်။

### $\color{cyan}{\text{2.3 Hungarian Algorithm}}$

Hungarian Algorithm ကို ရှိပြီးသား tracks များနှင့် လက်ရှိ frame မှ detections အသစ်များကို အကောင်းဆုံးကိုက်ညီအောင် matching လုပ်ရန် အသုံးပြုသည်။

IoU calculation မှ ရရှိလာသော တန်ဖိုးများကို အခြေခံ၍ cost matrix တစ်ခုကို ဖန်တီးသည်။

ဥပမာ -

\[
Cost = 1 - IoU
\]

ထို့ကြောင့် IoU မြင့်သော pair များတွင် cost နည်းပြီး IoU နိမ့်သော pair များတွင် cost မြင့်သည်။

Hungarian Algorithm သည် total assignment cost အနည်းဆုံးဖြစ်စေမည့် matching ကို ရှာဖွေပေးသည်။

ထို့အပြင် IoU threshold ကို အသုံးပြု၍ မသင့်လျော်သော matching များကို ပယ်ချနိုင်သည်။

## $\color{red}{\text{3. SORT Workflow}}$

SORT ၏ workflow ကို အဓိက stages ငါးခုဖြင့် ဖော်ပြနိုင်သည်။

### $\color{cyan}{\text{3.1 Object Detection}}$

ပထမဦးစွာ video frame တစ်ခုစီကို external object detector တစ်ခုထံ ပေးပို့သည်။

ဥပမာ -

- YOLO
- Faster R-CNN
- အခြား object detection models များ

Detector မှ object တစ်ခုစီအတွက် bounding box နှင့် confidence score များကို ရရှိသည်။

SORT တွင် built-in object detector မပါဝင်သောကြောင့် external detector တစ်ခုကို ချိတ်ဆက်အသုံးပြုရန် လိုအပ်သည်။

### $\color{cyan}{\text{3.2 Kalman Prediction}}$

Detection ရရှိပြီးနောက် ရှိပြီးသား tracks တစ်ခုစီအတွက် Kalman Filter ကို အသုံးပြု၍ နောက်လာမည့် frame တွင် ရှိနိုင်သည့် bounding box position ကို ခန့်မှန်းသည်။

ဤအဆင့်တွင် လက်ရှိ frame မှ observation အသစ်ကို မရရှိသေးသောကြောင့် prediction ကို အခြေခံ၍ ခန့်မှန်းထားခြင်းဖြစ်သည်။

### $\color{cyan}{\text{3.3 IoU Calculation}}$

Kalman Filter မှ ခန့်မှန်းထားသော bounding boxes များနှင့် detector မှ ရရှိလာသော bounding boxes များအကြား IoU ကို တွက်ချက်သည်။

ထို့နောက် IoU တန်ဖိုးများကို အခြေခံ၍ cost matrix တစ်ခုကို တည်ဆောက်သည်။

### $\color{cyan}{\text{3.4 Hungarian Assignment}}$

Cost matrix ကို အသုံးပြု၍ Hungarian Algorithm ဖြင့် ရှိပြီးသား tracks များနှင့် detections များကို matching လုပ်သည်။

Matching အောင်မြင်သော pair များသည် ယခင် track ID ကို ဆက်လက်အသုံးပြုနိုင်သည်။

### $\color{cyan}{\text{3.5 Track Management}}$

Matching ပြီးနောက် track များကို အဓိကအားဖြင့် အခြေအနေသုံးမျိုးဖြင့် စီမံခန့်ခွဲသည်။

**1. Matched Track**

ရှိပြီးသား track တစ်ခုနှင့် detection အသစ်တစ်ခု matching ဖြစ်ပါက detection မှရရှိသော observation ကို အသုံးပြု၍ Kalman Filter ကို update လုပ်သည်။

**2. Unmatched Detection**

Detection အသစ်တစ်ခုသည် ရှိပြီးသား track များနှင့် matching မဖြစ်ပါက track အသစ်တစ်ခုကို initialize လုပ်သည်။

**3. Unmatched Track**

ရှိပြီးသား track တစ်ခုသည် လက်ရှိ frame တွင် matching detection မရရှိပါက ချက်ချင်းဖျက်ပစ်ခြင်းမပြုဘဲ အချိန်အတိုင်းအတာတစ်ခုအထိ ဆက်လက်ထိန်းသိမ်းထားသည်။

ဤအချိန်အတွင်း Kalman Filter သည် prediction ကို ဆက်လက်လုပ်ဆောင်နိုင်သော်လည်း observation အသစ်မရရှိသေးသောကြောင့် measurement update မလုပ်နိုင်ပါ။

Track သည် သတ်မှတ်ထားသော frame အရေအတွက်ထက် ပိုကြာအောင် unmatched ဖြစ်နေပါက expired track အဖြစ် သတ်မှတ်ပြီး ဖယ်ရှားသည်။

## $\color{red}{\text{4. SORT State Representation}}$

SORT သည် Kalman Filter ကို အသုံးပြု၍ bounding box ၏ position နှင့် movement ကို ခန့်မှန်းသည်။

SORT paper တွင် အသုံးပြုထားသော state vector မှာ -

\[
x = [u,v,s,r,\dot{u},\dot{v},\dot{s}]^T
\]

ဖြစ်သည်။

ဤနေရာတွင် -

- \(u\): Bounding box ၏ horizontal center
- \(v\): Bounding box ၏ vertical center
- \(s\): Bounding box ၏ area
- \(r\): Bounding box ၏ aspect ratio
- \(\dot{u}\): Horizontal velocity
- \(\dot{v}\): Vertical velocity
- \(\dot{s}\): Bounding box area ပြောင်းလဲမှုနှုန်း

Aspect ratio \(r\) ကို constant အဖြစ် သတ်မှတ်ထားပြီး ၎င်း၏ velocity ကို state vector တွင် ထည့်သွင်းထားခြင်းမရှိပါ။

## $\color{red}{\text{5. Handling Occlusion}}$

Occlusion ဆိုသည်မှာ object တစ်ခုကို အခြား object တစ်ခု သို့မဟုတ် အတားအဆီးတစ်ခုက ခေတ္တဖုံးကွယ်ထားခြင်းဖြစ်သည်။

ဥပမာ - လူတစ်ယောက်သည် အခြားလူတစ်ယောက်၏ နောက်တွင် ခေတ္တကွယ်သွားပါက object detector သည် ၎င်းကို frame အချို့တွင် detect မလုပ်နိုင်တော့ပါ။

ဤအခြေအနေတွင် SORT သည် unmatched track ကို ချက်ချင်းဖယ်ရှားခြင်းမပြုဘဲ ခေတ္တဆက်လက်ထိန်းသိမ်းထားသည်။

Kalman Filter သည် detection မရရှိသည့်အချိန်တွင် prediction ကို ဆက်လက်လုပ်ဆောင်နိုင်သည်။

Object ပြန်ပေါ်လာပြီး detection အသစ်ရရှိပါက ယခင် track နှင့် matching ဖြစ်နိုင်သည်။ သို့သော် prediction သည် အချိန်ကြာလာသည်နှင့်အမျှ မှားယွင်းနိုင်ပြီး IoU-based matching သည် object identity ကို အပြည့်အဝအာမခံနိုင်ခြင်းမရှိပါ။

## $\color{red}{\text{6. Strengths and Limitations}}$

### $\color{cyan}{\text{6.1 Strengths}}$

- Simple architecture ဖြစ်သောကြောင့် နားလည်ရန်နှင့် implement လုပ်ရန် လွယ်ကူသည်။
- Real-time tracking အတွက် မြန်ဆန်သည်။
- External object detectors များနှင့် ချိတ်ဆက်အသုံးပြုနိုင်သည်။
- Kalman Filter နှင့် Hungarian Algorithm တို့ကို အသုံးပြုထားသောကြောင့် computational complexity နည်းသည်။
- MOT systems များအတွက် baseline tracker အဖြစ် အသုံးဝင်သည်။

### $\color{cyan}{\text{6.2 Limitations}}$

- Appearance features သို့မဟုတ် Re-Identification (ReID) ကို မသုံးထားပါ။
- Object များ အချင်းချင်း ဖြတ်သန်းသွားသည့်အခါ ID switches ဖြစ်နိုင်သည်။
- Long-term occlusion များကို ကိုင်တွယ်ရာတွင် အားနည်းသည်။
- Camera movement compensation မပါဝင်ပါ။
- Tracking performance သည် external object detector ၏ detection quality အပေါ် များစွာမူတည်သည်။

## $\color{red}{\text{7. AI Integration}}$

SORT ကို AI-based object detection model များနှင့် ပေါင်းစပ်အသုံးပြုနိုင်သည်။

ဥပမာ -

\[
YOLO + SORT
\]

ဤ architecture တွင် -

1. YOLO သည် video frame များအတွင်းရှိ object များကို detect လုပ်သည်။
2. Detection မှရရှိလာသော bounding boxes များကို SORT ထံ ပေးပို့သည်။
3. SORT သည် Kalman Filter, IoU နှင့် Hungarian Algorithm တို့ကို အသုံးပြု၍ object များကို track လုပ်သည်။
4. Track တစ်ခုစီအတွက် ID တစ်ခုကို သတ်မှတ်ပြီး နောက်လာမည့် frame များတွင် ဆက်လက်အသုံးပြုသည်။

SORT ကို deep learning-based detector တစ်ခုနှင့် ပေါင်းစပ်အသုံးပြုခြင်းဖြင့် real-time object tracking system တစ်ခုကို တည်ဆောက်နိုင်သည်။

သို့သော် SORT ကိုယ်တိုင်သည် deep learning-based tracker မဟုတ်ဘဲ motion prediction နှင့် geometric data association ကို အခြေခံထားသော tracking algorithm ဖြစ်သည်။

## $\color{red}{\text{8. Conclusion}}$

SORT သည် Kalman Filter, IoU နှင့် Hungarian Algorithm တို့ကို ပေါင်းစပ်အသုံးပြုထားသော simple and fast Multiple Object Tracking algorithm တစ်ခုဖြစ်သည်။

၎င်းသည် external object detector မှ ရရှိလာသော detections များကို အသုံးပြု၍ object များ၏ movement ကို ခန့်မှန်းခြင်း၊ detection များနှင့် tracks များကို matching လုပ်ခြင်းနှင့် track lifecycle ကို စီမံခန့်ခွဲခြင်းတို့ကို လုပ်ဆောင်သည်။

သို့သော် appearance information နှင့် advanced occlusion handling မပါဝင်သောကြောင့် object များ အချင်းချင်း ရောထွေးသွားသည့်အခါ ID switches ဖြစ်နိုင်သည်။

ထို့ကြောင့် SORT သည် MOT algorithms များကို လေ့လာခြင်းနှင့် အခြား advanced trackers များနှင့် နှိုင်းယှဉ်စမ်းသပ်ခြင်းတို့အတွက် အသုံးဝင်သော baseline algorithm တစ်ခုဖြစ်သည်။

## References:

1. Bewley, A., Ge, Z., Ott, L., Ramos, F., & Upcroft, B. (2016). *Simple Online and Realtime Tracking*. IEEE International Conference on Image Processing (ICIP). https://arxiv.org/abs/1602.00763
2. Kuhn, H. W. (1955). *The Hungarian Method for the Assignment Problem*. Naval Research Logistics Quarterly.
3. Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems*. Journal of Basic Engineering.