# $\color{#00c853}{\text{ByteTrack — Multi-Object Tracking}}$

**Repository-relative file path:** `overview_reports/3_ByteTrack_overview.md`

## $\color{red}{\text{1. Introduction}}$

ByteTrack သည် Multiple Object Tracking (MOT) algorithm တစ်ခုဖြစ်ပြီး 2022 ခုနှစ်တွင် Zhang et al. မှ မိတ်ဆက်ခဲ့သည်။

၎င်း၏ အဓိကအယူအဆမှာ Object Detection မှရရှိလာသော detection များကို confidence score မြင့်မားမှုအပေါ်သာ မူတည်၍ အသုံးမပြုဘဲ low-confidence detections များကိုပါ အသုံးချခြင်းဖြစ်သည်။

သာမန် tracking algorithm များတွင် confidence နည်းသော detection များကို ဖယ်ရှားပစ်လေ့ရှိသည်။ သို့သော် Object တစ်ခုသည် အခြား Object တစ်ခု၏နောက်တွင် ခဏတာကွယ်နေခြင်း သို့မဟုတ် partially occluded ဖြစ်နေခြင်းကြောင့် detection confidence ကျဆင်းနိုင်သည်။

ByteTrack သည် ထိုကဲ့သို့သော low-confidence detections များကို အသုံးပြု၍ ရှိပြီးသား tracks များနှင့် ပြန်လည်ချိတ်ဆက်ပေးနိုင်သည်။

## $\color{red}{\text{2. Main Components}}$

ByteTrack တွင် အဓိကပါဝင်သော components များမှာ အောက်ပါအတိုင်းဖြစ်သည်။

### $\color{cyan}{\text{2.1 Object Detector}}$

ByteTrack တွင် ကိုယ်ပိုင် Object Detection Model မပါဝင်ပါ။ YOLO သို့မဟုတ် အခြား Object Detection Model တစ်ခုမှ ထုတ်ပေးသော Bounding Boxes နှင့် Confidence Scores များကို အသုံးပြုသည်။

### $\color{cyan}{\text{2.2 Kalman Filter}}$

Kalman Filter သည် ရှိပြီးသား Track များ၏ လှုပ်ရှားမှုအခြေအနေကို ခန့်မှန်းပေးသည်။

၎င်းသည် ယခင် State နှင့် Motion Model ကို အသုံးပြု၍ နောက် Frame တွင် Object ၏ Bounding Box တည်နေရာကို Predict လုပ်ပေးသည်။

### $\color{cyan}{\text{2.3 Intersection over Union (IoU)}}$

IoU သည် Predicted Bounding Box နှင့် Detected Bounding Box တို့၏ Overlap ပမာဏကို တိုင်းတာပေးသည်။

\[
IoU = \frac{\text{Intersection Area}}{\text{Union Area}}
\]

IoU တန်ဖိုးသည် 0 မှ 1 အထိရှိပြီး တန်ဖိုးမြင့်လေလေ Bounding Box နှစ်ခု ပိုမိုထပ်နေသည်ဟု ဆိုနိုင်သည်။

### $\color{cyan}{\text{2.4 Linear Assignment / Hungarian Algorithm}}$

IoU မှရရှိလာသော Matching Costs များကို အသုံးပြု၍ Existing Tracks နှင့် Detections များကို ချိတ်ဆက်ပေးသည်။

Hungarian Algorithm သည် ဖြစ်နိုင်သော Matching များအနက် Global Assignment Cost ကို အနည်းဆုံးဖြစ်စေသော Assignment ကို ရှာဖွေပေးသည်။

### $\color{cyan}{\text{2.5 Confidence Thresholds}}$

ByteTrack သည် Detection Confidence Score များကို အခြေခံ၍ Detection များကို အုပ်စုနှစ်ခုခွဲထားသည်။

- **High-confidence detections:** Confidence သည် High Threshold နှင့်အထက်ရှိသော Detection များ။
- **Low-confidence detections:** Low Threshold နှင့်အထက်ရှိပြီး High Threshold ထက်နိမ့်သော Detection များ။

Threshold တန်ဖိုးများသည် Implementation နှင့် Dataset ပေါ်မူတည်၍ ပြောင်းလဲနိုင်သည်။

## $\color{red}{\text{3. Two-Stage Association Workflow}}$

ByteTrack ၏ အရေးအကြီးဆုံး အစိတ်အပိုင်းမှာ Two-Stage Association Strategy ဖြစ်သည်။

### $\color{cyan}{\text{Stage 1 — High-Confidence Association}}$

ပထမအဆင့်တွင် Existing Tracks များကို High-Confidence Detections များနှင့် ချိတ်ဆက်ပေးသည်။

လုပ်ဆောင်ပုံမှာ -

1. Kalman Filter ဖြင့် Existing Tracks များ၏ နောက် Frame တည်နေရာကို Predict လုပ်သည်။
2. Predicted Bounding Boxes နှင့် High-Confidence Detections များကြား IoU ကို တွက်ချက်သည်။
3. Hungarian Algorithm ကို အသုံးပြု၍ Matching ပြုလုပ်သည်။
4. Match ဖြစ်သော Tracks များကို Detection အသစ်များဖြင့် Update လုပ်သည်။

ပထမအဆင့်ပြီးနောက် Matched Tracks နှင့် Unmatched Tracks များ ရရှိလာသည်။

### $\color{cyan}{\text{Stage 2 — Low-Confidence Association}}$

ဒုတိယအဆင့်တွင် ပထမအဆင့်၌ Match မဖြစ်ခဲ့သော သက်ဆိုင်ရာ Existing Tracks များကို Low-Confidence Detections များနှင့် ထပ်မံချိတ်ဆက်ရန် ကြိုးစားသည်။

လုပ်ဆောင်ပုံမှာ -

1. Stage 1 တွင် Unmatched ဖြစ်နေသော Tracks များကို ရယူသည်။
2. ၎င်းတို့နှင့် Low-Confidence Detections များကြား IoU ကို တွက်ချက်သည်။
3. Linear Assignment ကို အသုံးပြု၍ ထပ်မံ Matching ပြုလုပ်သည်။
4. Match ဖြစ်ပါက သက်ဆိုင်ရာ Track ကို Detection အသစ်ဖြင့် Update လုပ်သည်။

ဤအဆင့်တွင် Match မဖြစ်သော Low-Confidence Detections များကို Track အသစ်ဖန်တီးရန် အသုံးမပြုဘဲ ပယ်ဖျက်ထားသည်။

### $\color{cyan}{\text{Track Initialization and Management}}$

- Unmatched High-Confidence Detection များသည် သတ်မှတ်ထားသော စည်းမျဉ်းများနှင့် ကိုက်ညီပါက Track အသစ်များ ဖန်တီးနိုင်သည်။
- Unmatched Low-Confidence Detection များကို Track အသစ်ဖန်တီးရန် အသုံးမပြုပါ။
- Match မဖြစ်သော Existing Tracks များကို Lost Track အဖြစ် သတ်မှတ်ပြီး သတ်မှတ်ထားသော အချိန်ကာလအတွင်း ထိန်းသိမ်းထားနိုင်သည်။
- သတ်မှတ်ထားသော အချိန်ကာလကျော်လွန်ပါက Track ကို ဖယ်ရှားနိုင်သည်။

## $\color{red}{\text{4. Practical Example}}$

Person တစ်ယောက်ကို Video Frame များအတွင်း Track လုပ်နေသည်ဟု ယူဆကြည့်ပါ။

| Frame | Detection Confidence | Tracking Result |
|---|---:|---|
| Frame 1 | 95% | Track ID 1 အသစ်ဖန်တီးသည် |
| Frame 2 | 90% | Stage 1 တွင် Track ID 1 နှင့် Match ဖြစ်သည် |
| Frame 3 | 35% | Stage 1 တွင် မတွေ့ပါက Stage 2 ဖြင့် Match လုပ်ရန် ကြိုးစားသည် |
| Frame 4 | 92% | Stage 1 တွင် Track ID 1 နှင့် ပြန်လည် Match ဖြစ်နိုင်သည် |

Frame 3 တွင် Person သည် အခြား Object တစ်ခု၏နောက်တွင် တစ်စိတ်တစ်ပိုင်းကွယ်နေသောကြောင့် Detection Confidence ကျဆင်းသွားနိုင်သည်။

သို့သော် Low-Confidence Detection သည် ရှိနေပြီး Existing Track နှင့် သင့်လျော်စွာ Match ဖြစ်ပါက Track ID 1 ကို ဆက်လက်ထိန်းသိမ်းနိုင်သည်။

ဤအချက်သည် ByteTrack ၏ အဓိကအားသာချက်ဖြစ်သည်။ သို့သော် Detection လုံးဝမရရှိသောအခြေအနေ သို့မဟုတ် Matching မဖြစ်နိုင်သောအခြေအနေများတွင် Identity ဆက်လက်ထိန်းသိမ်းနိုင်မည်ဟု အာမခံထားခြင်းမဟုတ်ပါ။

## $\color{red}{\text{5. AI Integration}}$

ByteTrack သည် Deep Learning Object Detection Model တစ်ခုမဟုတ်ပါ။ ၎င်းသည် Object Detector မှ ရရှိလာသော Detection Results များကို အသုံးပြုပြီး Multiple Objects များ၏ Tracks နှင့် IDs များကို စီမံပေးသော Tracking Algorithm ဖြစ်သည်။

ထို့ကြောင့် AI Model များနှင့် ပေါင်းစပ်အသုံးပြုနိုင်သည်။

### $\color{cyan}{\text{5.1 External AI Integration — Object Detection}}$

YOLO သို့မဟုတ် RT-DETR ကဲ့သို့သော Object Detection Model များကို ByteTrack ၏ Input အဖြစ် အသုံးပြုနိုင်သည်။

လုပ်ဆောင်ပုံမှာ -

1. Video Frame ကို Object Detection Model ထံ ပေးပို့သည်။
2. AI Detector သည် Object တစ်ခုစီအတွက် Bounding Box, Class Label နှင့် Confidence Score များကို ထုတ်ပေးသည်။
3. ByteTrack သည် ထို Detection Results များကို လက်ခံရယူသည်။
4. Two-Stage Association Strategy ကို အသုံးပြု၍ Tracks များနှင့် Detection များကို ချိတ်ဆက်ပေးသည်။
5. Object တစ်ခုစီအတွက် Track ID များကို ဆက်လက်ထိန်းသိမ်းပေးသည်။

### $\color{cyan}{\text{5.2 Optional AI Integration — Re-Identification}}$

ByteTrack ၏ မူလ Architecture တွင် Re-Identification (Re-ID) Model မပါဝင်ပါ။

သို့သော် Application လိုအပ်ချက်အရ Re-ID Model တစ်ခုကို ထပ်မံပေါင်းစပ်နိုင်သည်။

Re-ID Model သည် Object ၏ Visual Appearance Features များကို Feature Embeddings အဖြစ် ထုတ်ပေးနိုင်သည်။

ထို Embeddings များကို အသုံးပြု၍ Object များ၏ Appearance Similarity ကို နှိုင်းယှဉ်နိုင်သည်။

ဤနည်းလမ်းသည် Object များ ဖြတ်သန်းသွားလာခြင်း၊ Occlusion ဖြစ်ခြင်း သို့မဟုတ် Motion Information တစ်ခုတည်းဖြင့် ခွဲခြားရန်ခက်ခဲသော အခြေအနေများတွင် အထောက်အကူဖြစ်နိုင်သည်။

သို့သော် Re-ID Integration သည် ByteTrack ၏ မူလ Two-Stage Association Strategy ၏ မဖြစ်မနေလိုအပ်သော အစိတ်အပိုင်းမဟုတ်ပါ။

### $\color{cyan}{\text{5.3 Proposed AI Tracking Architecture}}$

အောက်ပါ Architecture သည် AI Detection Model နှင့် ByteTrack ကို ပေါင်းစပ်အသုံးပြုနိုင်သော အခြေခံပုံစံဖြစ်သည်။

```mermaid
flowchart TD
    A["Video Input"] --> B["Frame Extraction"]
    B --> C["Object Detection Model<br/>YOLO / RT-DETR"]
    C --> D["Bounding Boxes +<br/>Class Labels + Confidence Scores"]
    D --> E["ByteTrack"]

    E --> F["Kalman Filter Prediction"]
    F --> G["High-Confidence Association"]
    G --> H["Low-Confidence Association"]
    H --> I["Track Management"]
    I --> J["Tracking Results<br/>Bounding Boxes + Track IDs"]

    J --> K["Optional Re-ID Model"]
    K --> L["Appearance Features"]

    classDef input fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef ai fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef tracking fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef output fill:#e5e7eb,stroke:#64748b,color:#1f2937
    class A,B input
    class C,D,K,L ai
    class E,F,G,H,I tracking
    class J output
```

Re-ID Model ကို အထက်ပါပုံတွင် Optional Extension အဖြစ်သာ ဖော်ပြထားသည်။ မူလ ByteTrack Association Workflow တွင် Re-ID Model ကို မဖြစ်မနေအသုံးပြုရန် မလိုအပ်ပါ။

## $\color{red}{\text{6. Advantages}}$

1. Low-Confidence Detections များကို အသုံးချနိုင်ခြင်း။
2. Detection Confidence ယာယီကျဆင်းသည့်အခါ Existing Tracks များနှင့် ပြန်လည်ချိတ်ဆက်နိုင်ခြင်း။
3. Track Fragmentation နှင့် Identity Switches များကို လျှော့ချနိုင်ခြင်း။
4. Re-ID Model မပါဝင်ဘဲလည်း အလုပ်လုပ်နိုင်ခြင်း။
5. YOLO ကဲ့သို့သော Object Detection Model များနှင့် ပေါင်းစပ်အသုံးပြုရလွယ်ကူခြင်း။
6. Two-Stage Association Strategy ကြောင့် Real-Time Tracking Applications များအတွက် အသုံးဝင်ခြင်း။

## $\color{red}{\text{7. Limitations}}$

1. Detection Model ၏ Accuracy နှင့် Performance အပေါ် များစွာမူတည်ခြင်း။
2. Object လုံးဝကွယ်နေသော Severe Occlusion အခြေအနေတွင် Identity ကို အာမခံ၍ မထိန်းသိမ်းနိုင်ခြင်း။
3. Object များ အလွန်နီးကပ်စွာ ဖြတ်သန်းသွားလာသည့်အခါ IoU-Based Matching မှားယွင်းနိုင်ခြင်း။
4. Visual Appearance Features များကို မူလ Architecture တွင် အသုံးမပြုသောကြောင့် Similar Objects များကို ခွဲခြားရန် ခက်ခဲနိုင်ခြင်း။
5. Camera Movement သို့မဟုတ် ရုတ်တရက် Direction ပြောင်းလဲမှုများကြောင့် Tracking Performance ကျဆင်းနိုင်ခြင်း။
6. Low-Confidence Detections များတွင် False Positives ပါဝင်နိုင်ခြင်း။

## $\color{red}{\text{8. Comparison with SORT}}$

| Feature | SORT | ByteTrack |
|---|---|---|
| Kalman Filter | Yes | Yes |
| IoU Matching | Yes | Yes |
| Hungarian Algorithm | Yes | Yes |
| High-Confidence Association | Yes | Yes |
| Second-Stage Low-Confidence Association | No | Yes |
| Re-ID Required | No | No |
| External Detector Required | Yes | Yes |

SORT နှင့် ByteTrack နှစ်ခုစလုံးသည် Tracking-by-Detection Algorithms များဖြစ်သည်။

အဓိကကွာခြားချက်မှာ ByteTrack သည် ပထမအဆင့်တွင် Match မဖြစ်သော Tracks များအတွက် Low-Confidence Detections များကို အသုံးပြု၍ ဒုတိယအကြိမ် Matching ပြုလုပ်ပေးခြင်းဖြစ်သည်။

## $\color{red}{\text{9. Conclusion}}$

ByteTrack သည် SORT ၏ အခြေခံ Tracking Components များကို အသုံးပြုပြီး Low-Confidence Detections များကိုပါ ထည့်သွင်းစဉ်းစားနိုင်သော Two-Stage Association Strategy ကို မိတ်ဆက်ထားသည့် MOT Algorithm တစ်ခုဖြစ်သည်။

အထူးသဖြင့် Object များ၏ Detection Confidence ယာယီကျဆင်းသည့်အခါ ရှိပြီးသား Tracks များနှင့် ပြန်လည်ချိတ်ဆက်နိုင်ခြင်းသည် ၎င်း၏ အဓိကအားသာချက်ဖြစ်သည်။

YOLO ကဲ့သို့သော AI Object Detection Model များနှင့် ပေါင်းစပ်အသုံးပြုနိုင်ပြီး Real-Time Multi-Object Tracking Systems များအတွက် အသုံးဝင်သော ရွေးချယ်စရာတစ်ခုဖြစ်သည်။

## $\color{red}{\text{References}}$

1. Zhang, Y., et al. (2022). *ByteTrack: Multi-Object Tracking by Associating Every Detection Box*. European Conference on Computer Vision (ECCV).
2. Bewley, A., et al. (2016). *Simple Online and Realtime Tracking*. IEEE International Conference on Image Processing (ICIP).
3. Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems*. Journal of Basic Engineering.
4. Kuhn, H. W. (1955). *The Hungarian Method for the Assignment Problem*. Naval Research Logistics Quarterly.