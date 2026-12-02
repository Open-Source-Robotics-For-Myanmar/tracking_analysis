# $\color{#00c853}{\text{BoT-SORT (Robust Associations Multi-Pedestrian Tracking)}}$

## $\color{red}{\text{1. Introduction}}$

**BoT-SORT (Robust Associations Multi-Pedestrian Tracking)** သည် Multi-Object Tracking (MOT) algorithm တစ်ခုဖြစ်ပြီး SORT နှင့် ByteTrack တို့၏ tracking approach များကို အခြေခံကာ Object Association နှင့် Motion Estimation ကို ပိုမိုကောင်းမွန်စေရန် တိုးတက်ပြုပြင်ထားသည်။

BoT-SORT သည် အဓိကအားဖြင့် အောက်ပါပြဿနာများကို ဖြေရှင်းရန် ရည်ရွယ်သည်။

- Camera Movement ကြောင့် Object များ၏ apparent motion ပြောင်းလဲသွားခြင်း။
- Bounding Box Prediction နှင့် Localization တို့တွင် ဖြစ်ပေါ်နိုင်သော အမှားများ။
- Object များ အချင်းချင်း ဖြတ်သန်းသွားသောအခါ Data Association ခက်ခဲခြင်း။
- Detection Confidence နိမ့်ကျသွားသောအခါ Track များ ပျောက်ဆုံးသွားနိုင်ခြင်း။

BoT-SORT သည် Camera Motion Compensation (CMC), Improved Kalman Filter နှင့် ByteTrack ၏ Two-Stage Association Strategy တို့ကို အသုံးပြုထားသည်။

ထို့အပြင် Appearance-Based Re-ID ကို ထည့်သွင်းအသုံးပြုနိုင်သော BoT-SORT-ReID version လည်း ရှိသည်။

## $\color{red}{\text{2. Main Components}}$

### $\color{cyan}{\text{2.1 Camera Motion Compensation (CMC)}}$

Camera Motion Compensation သည် Camera ရွေ့လျားမှုကြောင့် ဖြစ်ပေါ်လာသော apparent object movement များကို လျှော့ချရန် အသုံးပြုသည်။

ဥပမာ - လူတစ်ဦးသည် နေရာတစ်ခုတွင် ရပ်နေသော်လည်း Camera သည် ညာဘက်သို့ ရွေ့လျားပါက Video Frame ထဲတွင် ထိုလူသည် ဘယ်ဘက်သို့ ရွေ့လျားသကဲ့သို့ မြင်ရနိုင်သည်။

Camera Movement ကို ထည့်သွင်းမစဉ်းစားပါက Tracker သည် ထို apparent movement ကို လူ၏ အမှန်တကယ်လှုပ်ရှားမှုဟု မှားယွင်းယူဆနိုင်သည်။

BoT-SORT သည် Consecutive Frames များမှ Visual Features သို့မဟုတ် Keypoints များကို အသုံးပြုပြီး Camera Movement ကို ခန့်မှန်းသည်။

လုပ်ဆောင်ပုံမှာ -

1. Consecutive Frames များမှ Visual Features များကို ရှာဖွေသည်။
2. Frame နှစ်ခုအကြား သက်ဆိုင်သော Features များကို Match လုပ်သည်။
3. ထို Features များ၏ Common Movement ကို ရှင်းပြနိုင်သော Geometric Transformation ကို ခန့်မှန်းသည်။
4. ရရှိလာသော Transformation ကို အသုံးပြုပြီး Camera Movement ကြောင့် ဖြစ်ပေါ်သော Motion ကို Compensate လုပ်သည်။

ဤလုပ်ငန်းစဉ်ကို Global Motion Compensation သို့မဟုတ် Camera Motion Compensation ဟုခေါ်သည်။

### $\color{cyan}{\text{2.2 Improved Kalman Filter}}$

BoT-SORT သည် Bounding Box State Representation ကို ပိုမိုကောင်းမွန်စေရန် Kalman Filter ကို ပြုပြင်အသုံးပြုထားသည်။

မူလ SORT တွင် Bounding Box ကို Center Position, Area နှင့် Aspect Ratio တို့ဖြင့် ကိုယ်စားပြုသည်။

DeepSORT တွင် Center Position, Aspect Ratio နှင့် Height တို့ကို အသုံးပြုသည်။

BoT-SORT တွင်မူ Bounding Box ၏ Width နှင့် Height ကို တိုက်ရိုက်ခန့်မှန်းသည်။

State Vector ကို အောက်ပါအတိုင်း ကိုယ်စားပြုနိုင်သည်။

\[
x_k =
\begin{bmatrix}
x_c & y_c & w & h &
\dot{x}_c & \dot{y}_c & \dot{w} & \dot{h}
\end{bmatrix}^{T}
\]

| Variable | Description |
|---|---|
| \(x_c,y_c\) | Bounding Box Center Coordinates |
| \(w,h\) | Bounding Box Width and Height |
| \(\dot{x}_c,\dot{y}_c\) | Center Movement Velocities |
| \(\dot{w},\dot{h}\) | Width and Height Change Rates |

Width နှင့် Height တို့သည် Object နှင့် Camera အကြား အကွာအဝေးပြောင်းလဲမှုကြောင့် ပြောင်းလဲနိုင်သည်။

ထို့ကြောင့် Aspect Ratio နှင့် Height မှ Width ကို ပြန်လည်တွက်ချက်ရန်မလိုဘဲ Width နှင့် Height ကို တိုက်ရိုက်ခန့်မှန်းနိုင်သည်။

ထို့အပြင် BoT-SORT သည် State Representation အသစ်နှင့် ကိုက်ညီစေရန် Kalman Filter ၏ Process Noise နှင့် Measurement Noise Covariance များကိုလည်း ပြုပြင်အသုံးပြုထားသည်။

### $\color{cyan}{\text{2.3 Appearance-Based Re-ID}}$

Appearance-Based Re-ID သည် Object များ၏ Visual Appearance ကို အသုံးပြုပြီး Track များနှင့် Detection များကို ခွဲခြားချိတ်ဆက်ရန် အသုံးပြုသည်။

ဥပမာ -

- Person A သည် အနီရောင်အင်္ကျီ ဝတ်ထားသည်။
- Person B သည် အပြာရောင်အင်္ကျီ ဝတ်ထားသည်။
- ၎င်းတို့သည် Camera ရှေ့တွင် အချင်းချင်း ဖြတ်သန်းသွားကြသည်။

ထိုအခါ Bounding Box များ ထပ်နေခြင်းကြောင့် IoU တစ်ခုတည်းကို အသုံးပြု၍ Identity ကို ခွဲခြားရန် ခက်ခဲနိုင်သည်။

Re-ID Model သည် Person တစ်ဦးစီ၏ Appearance ကို Numerical Embeddings အဖြစ် ထုတ်ပေးပြီး Cosine Distance ကဲ့သို့သော Similarity Measure များဖြင့် နှိုင်းယှဉ်နိုင်သည်။

BoT-SORT တွင် Appearance Re-ID သည် မဖြစ်မနေလိုအပ်သော Component မဟုတ်ပါ။

- **BoT-SORT:** Motion-Based Association နှင့် Camera Motion Compensation ကို အသုံးပြုသည်။
- **BoT-SORT-ReID:** Motion-Based Association အပြင် Appearance Embeddings များကိုပါ ထည့်သွင်းအသုံးပြုသည်။

BoT-SORT-ReID သည် Motion Information တစ်ခုတည်းဖြင့် ခွဲခြားရန် ခက်ခဲသောအခြေအနေများတွင် Identity Association ကို ပိုမိုကောင်းမွန်စေရန် ရည်ရွယ်သည်။

### $\color{cyan}{\text{2.4 Two-Stage Association}}$

BoT-SORT သည် ByteTrack ၏ Two-Stage Association Strategy ကို အသုံးပြုထားသည်။

**Stage 1 - High-Confidence Association**

High-Confidence Detection များကို လက်ရှိ Track များနှင့် ချိတ်ဆက်သည်။

Association အတွက် -

- IoU Distance
- Motion / Localization Information
- Optional Appearance Similarity

တို့ကို အသုံးပြုနိုင်သည်။

Hungarian Algorithm ကို အသုံးပြုပြီး Global Assignment ပြုလုပ်သည်။

**Stage 2 - Low-Confidence Association**

Stage 1 ပြီးနောက် Unmatched ဖြစ်နေသော Eligible Track များကို Low-Confidence Detection များနှင့် ထပ်မံချိတ်ဆက်ရန် ကြိုးစားသည်။

ဤအဆင့်တွင် IoU-Based Matching ကို အသုံးပြုသည်။

ထိုနည်းလမ်းသည် Detection Confidence နိမ့်ကျသွားသောအခါ Track များ အလွယ်တကူပျောက်ဆုံးသွားခြင်းကို လျှော့ချရန် အထောက်အကူပြုသည်။

Unmatched High-Confidence Detection များမှ Track အသစ်များကို စတင်နိုင်သော်လည်း Unmatched Low-Confidence Detection များကို ပုံမှန်အားဖြင့် Track အသစ်စတင်ရန် အသုံးမပြုပါ။

## $\color{red}{\text{3. BoT-SORT Workflow}}$

BoT-SORT ၏ အဓိကလုပ်ဆောင်ပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်။

1. **Object Detection** - External Object Detector မှ Bounding Boxes, Confidence Scores နှင့် Class Information များကို ရယူသည်။
2. **Camera Motion Estimation** - Consecutive Frames များမှ Visual Features များကို အသုံးပြုပြီး Camera Movement ကို ခန့်မှန်းသည်။
3. **Camera Motion Compensation** - Camera Movement ကြောင့် ဖြစ်ပေါ်သော Motion ကို Compensate လုပ်သည်။
4. **Kalman Filter Prediction** - Track များ၏ Bounding Box State များကို ခန့်မှန်းသည်။
5. **High-Confidence Association** - High-Confidence Detection များနှင့် Track များကို Association ပြုလုပ်သည်။
6. **Low-Confidence Association** - Unmatched Track များကို Low-Confidence Detection များနှင့် ထပ်မံချိတ်ဆက်သည်။
7. **Track Management** - Matched Track များကို Update လုပ်ပြီး Unmatched Detection များမှ Track အသစ်များကို စတင်နိုင်သည်။ သတ်မှတ်ထားသော အချိန်အတွင်း ပြန်လည်မတွေ့ရှိသော Track များကို ဖယ်ရှားသည်။

### $\color{cyan}{\text{3.1 Architecture Diagram}}$

```mermaid
flowchart TD
    A["Input Video"] --> B["External Object Detector"]
    A --> C["Camera Motion Estimation"]
    C --> D["Camera Motion Compensation"]
    B --> E["Bounding Boxes and Confidence Scores"]
    D --> F["Improved Kalman Filter"]
    E --> F
    F --> G["High-Confidence Association"]
    G --> H["IoU + Optional Re-ID"]
    H --> I["Hungarian Algorithm"]
    I --> J["Low-Confidence Association"]
    J --> K["IoU-Based Matching"]
    K --> L["Track Management"]
    L --> M["Tracking Results"]

    classDef input fill:#DCEBFF,stroke:#2563EB,color:#172554
    classDef process fill:#E0F2FE,stroke:#0284C7,color:#082F49
    classDef appearance fill:#DCFCE7,stroke:#16A34A,color:#14532D
    classDef output fill:#E5E7EB,stroke:#6B7280,color:#111827

    class A,B,E input
    class C,D,F,G,I,J,K process
    class H appearance
    class L,M output
```

## $\color{red}{\text{4. Example Scenario}}$

Shopping Mall တစ်ခုအတွင်း Camera တပ်ဆင်ထားပြီး လူအများအပြား လမ်းလျှောက်နေသည်ဟု ယူဆပါစို့။

ထိုအချိန်တွင် အောက်ပါအခြေအနေများ ဖြစ်ပေါ်လာသည်။

- **Situation 1:** Camera သည် ညာဘက်သို့ ရွေ့လျားသွားသည်။
- **Situation 2:** လူနှစ်ဦးသည် အချင်းချင်း ဖြတ်သန်းသွားကြသည်။
- **Situation 3:** လူတစ်ဦး၏ Detection Confidence သည် အခြားလူတစ်ဦးက တစ်စိတ်တစ်ပိုင်းကွယ်ထားခြင်းကြောင့် နိမ့်ကျသွားသည်။

BoT-SORT သည် အောက်ပါနည်းလမ်းများကို အသုံးပြုနိုင်သည်။

| Situation | Applied Component |
|---|---|
| Camera Movement | Camera Motion Compensation |
| Bounding Box Prediction | Improved Kalman Filter |
| Crossing Objects | IoU-Based Association နှင့် Optional Re-ID |
| Low Detection Confidence | Two-Stage Association |

ထိုနည်းလမ်းများသည် Camera Movement နှင့် Object Movement ကို ခွဲခြားစဉ်းစားရန်၊ Track Identity ကို ထိန်းသိမ်းရန်နှင့် Low-Confidence Detection များကြောင့် Track ပျောက်ဆုံးမှုကို လျှော့ချရန် အထောက်အကူပြုသည်။

## $\color{red}{\text{5. AI Model Integration}}$

BoT-SORT သည် External Object Detector နှင့် ပေါင်းစပ်အသုံးပြုသော Tracking-by-Detection Architecture ဖြစ်သည်။

### $\color{cyan}{\text{5.1 External Object Detector}}$

ဥပမာ -

- YOLO
- YOLOX
- RT-DETR

External Detector သည် Video Frame များမှ Object များကို ရှာဖွေပြီး Bounding Boxes နှင့် Confidence Scores များကို ထုတ်ပေးသည်။

ထို့နောက် BoT-SORT သည် ထို Detection များကို အသုံးပြုပြီး Multi-Object Tracking ပြုလုပ်သည်။

### $\color{cyan}{\text{5.2 Re-ID Model}}$

BoT-SORT-ReID ကို အသုံးပြုပါက Appearance Feature Extractor တစ်ခုကို ထပ်မံပေါင်းစပ်နိုင်သည်။

Re-ID Model သည် Detection တစ်ခုစီ၏ Appearance Embeddings များကို ထုတ်ပေးပြီး Track များနှင့် Detection များ၏ Identity Similarity ကို နှိုင်းယှဉ်ရာတွင် အသုံးပြုသည်။

### $\color{cyan}{\text{5.3 Optional AI Extensions}}$

Application လိုအပ်ချက်အပေါ် မူတည်၍ အောက်ပါ AI Model များကိုလည်း ထပ်မံပေါင်းစပ်နိုင်သည်။

- Pose Estimation Model
- Segmentation Model
- Action Recognition Model

ဤ Model များသည် မူလ BoT-SORT ၏ မဖြစ်မနေလိုအပ်သော Components များမဟုတ်ပါ။

## $\color{red}{\text{6. Advantages}}$

- **Camera Motion Compensation:** Camera ရွေ့လျားမှုကြောင့် ဖြစ်ပေါ်သော Apparent Motion များကို လျှော့ချနိုင်သည်။
- **Improved Bounding Box Estimation:** Width နှင့် Height ကို တိုက်ရိုက်ခန့်မှန်းခြင်းဖြင့် Bounding Box Localization ကို ပိုမိုကောင်းမွန်စေရန် ရည်ရွယ်ထားသည်။
- **Low-Confidence Detection Recovery:** ByteTrack ၏ Two-Stage Association ကို အသုံးပြု၍ Low-Confidence Detection များနှင့် Track များကို ပြန်လည်ချိတ်ဆက်နိုင်သည်။
- **Appearance-Based Association:** BoT-SORT-ReID တွင် Appearance Features များကို အသုံးပြု၍ Identity Association ကို ပိုမိုကောင်းမွန်စေနိုင်သည်။
- **Flexible Architecture:** Motion-Based Tracking နှင့် Optional Appearance-Based Tracking တို့ကို အသုံးပြုနိုင်သည်။

## $\color{red}{\text{7. Limitations}}$

- **Camera Motion Estimation Errors:** Camera Motion Compensation ၏ ခန့်မှန်းမှု မမှန်ကန်ပါက Tracking Performance ကို ထိခိုက်စေနိုင်သည်။
- **Severe Occlusion:** Object တစ်ခုသည် ကြာရှည်စွာ ပျောက်ကွယ်နေပါက မူလ Track ID ကို ပြန်လည်ထိန်းသိမ်းရန် ခက်ခဲနိုင်သည်။
- **Similar Appearance:** လူအများအပြား၏ Appearance ဆင်တူနေပါက Re-ID Model သည် မှားယွင်းသော Association ပြုလုပ်နိုင်သည်။
- **Detection Dependency:** External Detector ၏ Quality သည် Tracking Performance ကို တိုက်ရိုက်သက်ရောက်စေသည်။
- **Computational Cost:** Re-ID Model နှင့် Camera Motion Estimation တို့ကို ထပ်မံအသုံးပြုခြင်းကြောင့် Basic SORT ကဲ့သို့သော Tracker များထက် Computational Cost ပိုမိုများပြားနိုင်သည်။

## $\color{red}{\text{8. Comparison with Previous Trackers}}$

| Algorithm | Main Contribution |
|---|---|
| SORT | Kalman Filter, IoU နှင့် Hungarian Algorithm |
| ByteTrack | High-Confidence နှင့် Low-Confidence Two-Stage Association |
| DeepSORT | Appearance-Based Re-ID |
| OC-SORT | Observation-Centric Motion Association နှင့် Recovery |
| BoT-SORT | Camera Motion Compensation, Improved Kalman Filter နှင့် ByteTrack-Based Association |

BoT-SORT သည် ယခင် Tracker များ၏ အယူအဆများကို ပေါင်းစပ်ပြီး Camera Motion နှင့် Object Association ပြဿနာများကို ပိုမိုကောင်းမွန်စေရန် ရည်ရွယ်ထားသည်။

## $\color{red}{\text{9. Conclusion}}$

BoT-SORT သည် Multi-Object Tracking တွင် Camera Movement, Bounding Box Estimation နှင့် Data Association တို့ကို ပိုမိုကောင်းမွန်စေရန် တီထွင်ထားသော Tracking Algorithm တစ်ခုဖြစ်သည်။

၎င်းသည် Camera Motion Compensation, Improved Kalman Filter နှင့် ByteTrack ၏ Two-Stage Association Strategy တို့ကို အသုံးပြုထားသည်။

ထို့အပြင် BoT-SORT-ReID တွင် Appearance-Based Re-ID ကို ထည့်သွင်းအသုံးပြုနိုင်သောကြောင့် Motion Information တစ်ခုတည်းဖြင့် Identity ခွဲခြားရန် ခက်ခဲသော အခြေအနေများတွင် ပိုမိုကောင်းမွန်သော Association ပြုလုပ်နိုင်သည်။

သို့သော် BoT-SORT သည် အခြေအနေအားလုံးတွင် အကောင်းဆုံးဖြစ်သည်ဟု မဆိုနိုင်ပါ။ အသုံးပြုမည့် Application, Camera Configuration, Object Type, Occlusion Level နှင့် Computational Resources များအပေါ် မူတည်၍ သင့်လျော်သော Tracker ကို ရွေးချယ်သင့်သည်။

## $\color{red}{\text{References}}$

1. Aharon, N., Orfaig, R., and Bobrovsky, B.-Z. (2022). *BoT-SORT: Robust Associations Multi-Pedestrian Tracking*. arXiv:2206.14651.
   - https://arxiv.org/abs/2206.14651
2. BoT-SORT Official GitHub Repository:
   - https://github.com/NirAharon/BoT-SORT
3. Zhang, Y., et al. (2022). *ByteTrack: Multi-Object Tracking by Associating Every Detection Box*. ECCV 2022.
   - https://arxiv.org/abs/2110.06864
4. Wojke, N., Bewley, A., and Paulus, D. (2017). *Simple Online and Realtime Tracking with a Deep Association Metric*. ICIP 2017.
   - https://arxiv.org/abs/1703.07402