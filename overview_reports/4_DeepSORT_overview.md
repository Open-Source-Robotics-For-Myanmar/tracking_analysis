# $\color{#00c853}{\text{DeepSORT — Deep Simple Online and Realtime Tracking}}$

**Repository-relative file path:** `overview_reports/4_DeepSORT_overview.md`

## $\color{red}{\text{1. Introduction}}$

DeepSORT (Deep Simple Online and Realtime Tracking) သည် SORT algorithm ကို တိုးချဲ့ထားသော Multiple Object Tracking (MOT) algorithm တစ်ခုဖြစ်သည်။

SORT တွင် Kalman Filter နှင့် IoU-Based Matching ကို အသုံးပြု၍ Object များကို Track လုပ်သော်လည်း Object များ ဖြတ်သန်းသွားလာခြင်း သို့မဟုတ် Occlusion ဖြစ်ခြင်းတို့ကြောင့် Identity Switch (ID Switch) ဖြစ်ပေါ်နိုင်သည်။

DeepSORT သည် ထိုပြဿနာကို လျှော့ချနိုင်ရန် Deep Appearance Descriptor ဟုခေါ်သော Re-Identification (Re-ID) Feature Extractor ကို ထပ်မံထည့်သွင်းထားသည်။

၎င်းသည် Motion Information နှင့် Appearance Information နှစ်မျိုးလုံးကို အသုံးပြု၍ Detection များနှင့် Existing Tracks များကို ပိုမိုကောင်းမွန်စွာ ချိတ်ဆက်ပေးနိုင်သည်။

## $\color{red}{\text{2. Main Components}}$

### $\color{cyan}{\text{2.1 Object Detector}}$

DeepSORT တွင် ကိုယ်ပိုင် Object Detection Model မပါဝင်ပါ။ YOLO ကဲ့သို့သော External Object Detection Model တစ်ခုကို အသုံးပြုနိုင်သည်။

Detector မှ Bounding Boxes နှင့် Confidence Scores များကို ထုတ်ပေးပြီး DeepSORT သည် ထို Detection Results များကို Tracking အတွက် အသုံးပြုသည်။

### $\color{cyan}{\text{2.2 Kalman Filter}}$

Kalman Filter သည် Existing Tracks များ၏ Motion State ကို ခန့်မှန်းပေးသည်။

ယခင် State နှင့် Motion Model ကို အသုံးပြု၍ နောက် Frame တွင် Object ၏ Bounding Box တည်နေရာကို Predict လုပ်ပေးသည်။

DeepSORT တွင် Kalman Filter ၏ Prediction ကို အသုံးပြု၍ Detection တစ်ခုသည် Track တစ်ခုနှင့် Motion အရ ကိုက်ညီမှုရှိမရှိ စစ်ဆေးနိုင်သည်။

### $\color{cyan}{\text{2.3 Appearance Feature Extractor (Re-ID Model)}}$

DeepSORT ၏ အဓိကတိုးတက်မှုမှာ Deep Learning-Based Appearance Feature Extractor ဖြစ်သည်။

Re-ID (Person Re-Identification) သည် မတူညီသော Frame များတွင် တွေ့ရှိရသော Person နှစ်ခုသည် တူညီသော Person ဖြစ်နိုင်မဖြစ်နိုင်ကို Appearance Information အပေါ်မူတည်၍ ခွဲခြားပေးသည်။

Re-ID Model သည် Detected Object တစ်ခုစီ၏ Visual Appearance ကို Numerical Feature Vector အဖြစ် ပြောင်းလဲပေးသည်။ ထို Vector ကို Feature Embedding ဟုခေါ်သည်။

ဥပမာ -

\[
f_A=[0.2,0.7,0.1,0.9]
\]

\[
f_B=[0.21,0.68,0.12,0.88]
\]

အထက်ပါ Vector များသည် ရှင်းလင်းချက်အတွက် ရိုးရှင်းစွာ ဖော်ပြထားသော ဥပမာများသာဖြစ်သည်။ လက်တွေ့ Re-ID Model များတွင် ပိုမိုများပြားသော Dimensions များ ပါဝင်နိုင်သည်။

### $\color{cyan}{\text{2.4 Mahalanobis Distance}}$

Mahalanobis Distance သည် Detection တစ်ခုနှင့် Kalman Filter မှ Predict လုပ်ထားသော Track တစ်ခုတို့၏ Motion Compatibility ကို တိုင်းတာပေးသည်။

၎င်းသည် Prediction Uncertainty ကိုပါ ထည့်သွင်းစဉ်းစားနိုင်သည်။

\[
d^{(1)}(i,j)=
(d_j-y_i)^T S_i^{-1}(d_j-y_i)
\]

Where -

- \(d_j\) = Detection Measurement
- \(y_i\) = Track ၏ Predicted Measurement
- \(S_i\) = Predicted Measurement Covariance

Distance တန်ဖိုး နည်းလေလေ Detection သည် သက်ဆိုင်ရာ Track ၏ Motion Prediction နှင့် ပိုမိုကိုက်ညီနိုင်လေလေဖြစ်သည်။

### $\color{cyan}{\text{2.5 Cosine Similarity and Cosine Distance}}$

Cosine Similarity သည် Feature Embeddings နှစ်ခု၏ ဦးတည်ရာထောင့် (Angular Similarity) ကို အခြေခံ၍ Appearance Similarity ကို တိုင်းတာပေးသည်။

\[
\text{Cosine Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Cosine Similarity ၏ သင်္ချာဆိုင်ရာ တန်ဖိုးအကွာအဝေးသည် -1 မှ 1 အထိဖြစ်သည်။ တန်ဖိုး ပိုမိုမြင့်မားလေလေ Embeddings နှစ်ခု၏ ဦးတည်ရာ ပိုမိုဆင်တူလေလေဖြစ်သည်။

Cosine Distance ကို အောက်ပါအတိုင်း တွက်ချက်နိုင်သည်။

\[
D_{\text{cosine}}=1-\text{Cosine Similarity}
\]

- Cosine Distance နည်းပါက Appearance ပိုမိုဆင်တူသည်။
- Cosine Distance များပါက Appearance ပိုမိုကွာခြားသည်။

Cosine Similarity သည် Identity ကို အတည်ပြုသည့် နည်းလမ်းမဟုတ်ဘဲ Appearance အပေါ်အခြေခံသော Matching Evidence တစ်ခုဖြစ်သည်။

### $\color{cyan}{\text{2.6 Matching Cascade and Hungarian Algorithm}}$

DeepSORT သည် Matching Cascade ကို အသုံးပြု၍ Track များနှင့် Detection များကို အဆင့်လိုက် ချိတ်ဆက်ပေးသည်။

Matching Cascade သည် မကြာသေးမီက Update လုပ်ထားသော Tracks များကို ပိုမိုဦးစားပေးသည်။

Hungarian Algorithm ကို အသုံးပြု၍ သတ်မှတ်ထားသော Cost Matrix အပေါ်မူတည်ကာ Global Assignment ပြုလုပ်ပေးသည်။

## $\color{red}{\text{3. Two Types of Association Information}}$

DeepSORT ၏ Association Process တွင် အဓိက Information နှစ်မျိုးကို အသုံးပြုသည်။

### $\color{cyan}{\text{3.1 Motion Information}}$

Motion Information ကို Kalman Filter မှ ရရှိသော Prediction များအပေါ် အခြေခံ၍ အသုံးပြုသည်။

Mahalanobis Distance ကို အသုံးပြု၍ Detection တစ်ခုသည် Track ၏ Predicted Position နှင့် မည်မျှကိုက်ညီမှုရှိကြောင်း စစ်ဆေးသည်။

### $\color{cyan}{\text{3.2 Appearance Information}}$

Appearance Information ကို Deep Re-ID Model မှ ထုတ်ပေးသော Feature Embeddings များမှ ရရှိသည်။

Cosine Distance ကို အသုံးပြု၍ Detection နှင့် Track တို့၏ Visual Appearance Similarity ကို နှိုင်းယှဉ်သည်။

### $\color{cyan}{\text{3.3 Combining Both Information Sources}}$

DeepSORT သည် Motion Information နှင့် Appearance Information တို့ကို ပေါင်းစပ်အသုံးပြု၍ Association ဆုံးဖြတ်ချက်များကို ပိုမိုကောင်းမွန်စေသည်။

Motion Information တစ်ခုတည်းဖြင့် ခွဲခြားရန်ခက်ခဲသော အခြေအနေများတွင် Appearance Information သည် အထောက်အကူဖြစ်နိုင်သည်။

ဥပမာအားဖြင့် Person နှစ်ယောက် ဖြတ်သန်းသွားလာသောအခါ Bounding Boxes များ ထပ်နေခြင်းကြောင့် Motion-Based Matching တစ်ခုတည်းဖြင့် Identity ကို ခွဲခြားရန် ခက်ခဲနိုင်သည်။ ထိုအခါ Re-ID Feature Embeddings များကို နှိုင်းယှဉ်ခြင်းဖြင့် သက်ဆိုင်ရာ Track နှင့် Detection ကို ချိတ်ဆက်နိုင်ရန် အထောက်အကူပြုသည်။

## $\color{red}{\text{4. DeepSORT Workflow}}$

DeepSORT ၏ အခြေခံ Workflow မှာ အောက်ပါအတိုင်းဖြစ်သည်။

1. **Object Detection:** External Detector မှ Video Frame များအတွင်းရှိ Object များကို ရှာဖွေပြီး Bounding Boxes များ ထုတ်ပေးသည်။
2. **Kalman Prediction:** Existing Tracks များ၏ နောက် Frame တည်နေရာကို Predict လုပ်သည်။
3. **Feature Extraction:** Re-ID Model သည် Detection တစ်ခုစီ၏ Appearance Feature Embeddings များကို ထုတ်ပေးသည်။
4. **Motion Gating:** Mahalanobis Distance ကို အသုံးပြု၍ Motion အရ မဖြစ်နိုင်သော Matching Candidate များကို ဖယ်ရှားသည်။
5. **Appearance Matching:** Cosine Distance ကို အသုံးပြု၍ Appearance Similarity ကို နှိုင်းယှဉ်သည်။
6. **Matching Cascade:** မကြာသေးမီက Update လုပ်ထားသော Tracks များကို ဦးစားပေး၍ Matching ပြုလုပ်သည်။
7. **Hungarian Assignment:** သတ်မှတ်ထားသော Cost Matrix အပေါ်မူတည်၍ Tracks နှင့် Detections များကို ချိတ်ဆက်သည်။
8. **IoU-Based Matching:** ပထမ Association အဆင့်တွင် မချိတ်ဆက်နိုင်သေးသော သက်ဆိုင်ရာ Tracks နှင့် Detections များအတွက် IoU-Based Matching ကို ထပ်မံအသုံးပြုသည်။
9. **Track Management:** Matched Tracks များကို Update လုပ်ပြီး Unmatched Detections များအတွက် Track အသစ်ဖန်တီးခြင်းနှင့် Unmatched Tracks များကို စီမံခြင်းတို့ ပြုလုပ်သည်။

## $\color{red}{\text{5. Matching Cascade}}$

Matching Cascade သည် DeepSORT ၏ ထူးခြားသော Association Strategy တစ်ခုဖြစ်သည်။

Track တစ်ခုစီ၏ နောက်ဆုံး Detection Update ပြုလုပ်ခဲ့သည့်အချိန်ကို အခြေခံ၍ Matching Priority သတ်မှတ်ပေးသည်။

ဥပမာ -

| Track | Last Successful Update |
|---|---|
| Track 1 | Current Frame - 1 |
| Track 2 | Current Frame - 3 |
| Track 3 | Current Frame - 8 |

ဤအခြေအနေတွင် Track 1 သည် မကြာသေးမီက Update ရရှိထားသောကြောင့် Track 3 ထက် ပိုမိုဦးစားပေးခံရသည်။

ဤနည်းလမ်းသည် မကြာသေးမီက Observation ရရှိထားသော Tracks များကို ဦးစားပေး၍ Association ပြုလုပ်နိုင်စေသည်။

## $\color{red}{\text{6. Practical Example}}$

Person နှစ်ယောက်ကို CCTV Video တစ်ခုအတွင်း Track လုပ်နေသည်ဟု ယူဆကြည့်ပါ။

- Person A တွင် Track ID 1 ရှိသည်။
- Person B တွင် Track ID 2 ရှိသည်။
- ၎င်းတို့သည် တစ်ဦးနှင့်တစ်ဦး ဖြတ်သန်းသွားလာကြသည်။
- Bounding Boxes များ ထပ်နေသောကြောင့် Motion-Based Association သည် မရှင်းလင်းတော့ပါ။

ဤအခြေအနေတွင် DeepSORT သည် -

1. Kalman Filter မှရရှိသော Motion Prediction များကို အသုံးပြုသည်။
2. Re-ID Model မှ ထုတ်ပေးသော Appearance Embeddings များကို ရယူသည်။
3. Mahalanobis Distance ဖြင့် Motion Compatibility ကို စစ်ဆေးသည်။
4. Cosine Distance ဖြင့် Appearance Similarity ကို နှိုင်းယှဉ်သည်။
5. Matching Cascade နှင့် Hungarian Algorithm ကို အသုံးပြု၍ Association ပြုလုပ်သည်။

ထိုနည်းလမ်းသည် Person A နှင့် Person B တို့၏ Identity များကို မှန်ကန်စွာ ဆက်လက်ထိန်းသိမ်းနိုင်ရန် အထောက်အကူပြုသည်။

သို့သော် Person နှစ်ယောက်၏ Appearance အလွန်ဆင်တူနေခြင်း သို့မဟုတ် Motion နှင့် Appearance Information နှစ်မျိုးလုံး မရှင်းလင်းသောအခြေအနေများတွင် ID Switch ဖြစ်ပေါ်နိုင်သေးသည်။

## $\color{red}{\text{7. AI Integration}}$

DeepSORT သည် AI Object Detection Model နှင့် Deep Re-ID Model တို့ကို ပေါင်းစပ်အသုံးပြုသော Tracking Architecture တစ်ခုဖြစ်သည်။

### $\color{cyan}{\text{7.1 External AI Integration — Object Detection}}$

YOLO သို့မဟုတ် RT-DETR ကဲ့သို့သော Object Detection Model များကို External Detector အဖြစ် အသုံးပြုနိုင်သည်။

Detector သည် -

- Bounding Boxes
- Class Labels
- Confidence Scores

တို့ကို ထုတ်ပေးသည်။

DeepSORT သည် ထို Detection Results များကို Tracking Pipeline ၏ Input အဖြစ် အသုံးပြုသည်။

### $\color{cyan}{\text{7.2 Internal AI Integration — Re-ID Feature Extraction}}$

DeepSORT ၏ မူလ Architecture တွင် Deep Appearance Feature Extractor ပါဝင်သည်။

Re-ID Model သည် Detected Object တစ်ခုစီ၏ Appearance ကို Feature Embedding အဖြစ် ပြောင်းလဲပေးသည်။

ထို Embeddings များကို Cosine Distance ဖြင့် နှိုင်းယှဉ်၍ Track Association အတွက် အသုံးပြုသည်။

ဤအချက်သည် DeepSORT နှင့် SORT၊ ByteTrack တို့အကြား အရေးကြီးသော ကွာခြားချက်တစ်ခုဖြစ်သည်။

### $\color{cyan}{\text{7.3 Proposed AI Tracking Architecture}}$

အောက်ပါ Architecture သည် Object Detection Model နှင့် Re-ID Model တို့ကို DeepSORT နှင့် ပေါင်းစပ်အသုံးပြုသည့် ပုံစံဖြစ်သည်။

```mermaid
flowchart TD
    A["Video Input"] --> B["Frame Extraction"]
    B --> C["Object Detection Model<br/>YOLO / RT-DETR"]
    C --> D["Bounding Boxes +<br/>Class Labels + Confidence Scores"]

    D --> E["DeepSORT Tracking Pipeline"]

    E --> F["Kalman Filter Prediction"]
    E --> G["Re-ID Feature Extractor"]

    G --> H["Appearance Embeddings"]
    F --> I["Motion Information"]
    H --> J["Appearance Information"]

    I --> K["Motion Gating<br/>Mahalanobis Distance"]
    J --> L["Appearance Matching<br/>Cosine Distance"]

    K --> M["Matching Cascade"]
    L --> M

    M --> N["Hungarian Assignment"]
    N --> O["IoU-Based Secondary Matching"]
    O --> P["Track Management"]
    P --> Q["Tracking Results<br/>Bounding Boxes + Track IDs"]

    classDef input fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef ai fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef tracking fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef output fill:#e5e7eb,stroke:#64748b,color:#1f2937

    class A,B input
    class C,D,G,H ai
    class E,F,I,J,K,L,M,N,O,P tracking
    class Q output
```

ဤ Architecture တွင် Object Detection နှင့် Re-ID Model တို့သည် AI Model များဖြစ်ပြီး DeepSORT သည် ၎င်းတို့မှရရှိသော Information များကို အသုံးပြု၍ Tracking နှင့် Data Association ကို ဆောင်ရွက်ပေးသည်။

## $\color{red}{\text{8. Advantages}}$

1. Appearance Information ကို အသုံးပြု၍ ID Switch ဖြစ်ပေါ်မှုကို လျှော့ချနိုင်ခြင်း။
2. Motion Information တစ်ခုတည်းဖြင့် ခွဲခြားရန်ခက်ခဲသော Object များကို Appearance အပေါ်မူတည်၍ ခွဲခြားနိုင်ခြင်း။
3. Re-ID Feature Embeddings များကို အသုံးပြု၍ Object Identity ကို ပိုမိုကောင်းမွန်စွာ ထိန်းသိမ်းနိုင်ခြင်း။
4. Kalman Filter နှင့် Motion Prediction ကို ဆက်လက်အသုံးပြုနိုင်ခြင်း။
5. YOLO ကဲ့သို့သော Object Detection Model များနှင့် ပေါင်းစပ်အသုံးပြုနိုင်ခြင်း။
6. Matching Cascade ကြောင့် မကြာသေးမီက Update ရရှိထားသော Tracks များကို ဦးစားပေးနိုင်ခြင်း။

## $\color{red}{\text{9. Limitations}}$

1. Re-ID Model ကြောင့် SORT နှင့် ByteTrack တို့ထက် Computational Cost ပိုမိုများပြားနိုင်ခြင်း။
2. Appearance Embeddings များ၏ Quality အပေါ် များစွာမူတည်ခြင်း။
3. ဆင်တူသော အဝတ်အစားများ ဝတ်ဆင်ထားသော Person များကို ခွဲခြားရန် ခက်ခဲနိုင်ခြင်း။
4. အလွန်ကြာရှည်သော Occlusion ဖြစ်ပေါ်သည့်အခါ Identity ကို အာမခံ၍ ပြန်လည်ရှာဖွေနိုင်ခြင်းမရှိခြင်း။
5. Lighting Conditions၊ Viewpoint Changes နှင့် Camera Quality တို့ကြောင့် Appearance Features များ ပြောင်းလဲနိုင်ခြင်း။
6. Object Detection Model ၏ Accuracy နှင့် Performance အပေါ်လည်း မူတည်နေခြင်း။

## $\color{red}{\text{10. Comparison with SORT and ByteTrack}}$

| Feature | SORT | ByteTrack | DeepSORT |
|---|---|---|---|
| Kalman Filter | Yes | Yes | Yes |
| IoU Matching | Yes | Yes | Yes |
| Hungarian Algorithm | Yes | Yes | Yes |
| Low-Confidence Second Association | No | Yes | No, not ByteTrack's strategy |
| Deep Appearance Features | No | No | Yes |
| Re-ID Model in Original Architecture | No | No | Yes |
| Motion-Based Association | Yes | Yes | Yes |
| Appearance-Based Association | No | No | Yes |

SORT နှင့် ByteTrack တို့သည် Motion-Based Association ကို အဓိကအသုံးပြုကြသည်။

ByteTrack သည် Low-Confidence Detections များကို အသုံးပြုနိုင်သော Two-Stage Association Strategy ကို ထည့်သွင်းထားသည်။

DeepSORT သည် Re-ID Model မှရရှိသော Appearance Features များကို အသုံးပြု၍ Motion Information နှင့် Appearance Information နှစ်မျိုးလုံးအပေါ် မူတည်ပြီး Association ပြုလုပ်သည်။

## $\color{red}{\text{11. Conclusion}}$

DeepSORT သည် SORT ၏ အခြေခံ Tracking Architecture ကို တိုးချဲ့ထားပြီး Deep Appearance Descriptor ကို ထည့်သွင်းအသုံးပြုသော Multiple Object Tracking Algorithm တစ်ခုဖြစ်သည်။

၎င်း၏ အဓိကအားသာချက်မှာ Motion Information တစ်ခုတည်းအပေါ် မူတည်ခြင်းမဟုတ်ဘဲ Re-ID Feature Embeddings များကိုပါ အသုံးပြု၍ Object Identity များကို ပိုမိုကောင်းမွန်စွာ ခွဲခြားနိုင်ခြင်းဖြစ်သည်။

YOLO ကဲ့သို့သော Object Detection Model နှင့် Deep Re-ID Model တို့ကို ပေါင်းစပ်အသုံးပြုခြင်းဖြင့် Multi-Object Tracking Applications များတွင် အသုံးဝင်သော Architecture တစ်ခုဖြစ်လာနိုင်သည်။

## $\color{red}{\text{References}}$

1. Wojke, N., Bewley, A., & Paulus, D. (2017). *Simple Online and Realtime Tracking with a Deep Association Metric*. IEEE International Conference on Image Processing (ICIP).
2. Bewley, A., et al. (2016). *Simple Online and Realtime Tracking*. IEEE International Conference on Image Processing (ICIP).
3. Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems*. Journal of Basic Engineering.
4. Kuhn, H. W. (1955). *The Hungarian Method for the Assignment Problem*. Naval Research Logistics Quarterly.