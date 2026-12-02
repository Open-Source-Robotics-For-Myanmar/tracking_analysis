# $\color{#00c853}{\text{OC-SORT (Observation-Centric SORT)}}$

**Repository-relative file path:** `overview_reports/5_OC_SORT_overview.md`

## $\color{red}{\text{1. Introduction}}$

**OC-SORT (Observation-Centric SORT)** သည် မူလ SORT algorithm ၏ အားနည်းချက်များကို ဖြေရှင်းရန် ရည်ရွယ်ထားသော Online Multi-Object Tracking algorithm တစ်ခုဖြစ်သည်။

မူလ SORT သည် object များ၏ နောက်တစ်ဆင့်တည်နေရာကို ခန့်မှန်းရန် Kalman Filter ကို အသုံးပြုသည်။ သို့သော် object တစ်ခုသည် ရုတ်တရက် ဦးတည်ရာပြောင်းလဲသွားခြင်း သို့မဟုတ် အခြား object တစ်ခု၏ နောက်ကွယ်တွင် ခဏတာကွယ်ပျောက်သွားခြင်း (Occlusion) ဖြစ်ပေါ်ပါက Kalman Filter ၏ prediction သည် အမှန်တကယ်တည်နေရာနှင့် ကွာဟလာနိုင်သည်။

ထိုအခြေအနေတွင် tracker သည် object ၏ မူလ Track ID ကို ဆက်လက်ထိန်းသိမ်းရန် အခက်အခဲရှိလာနိုင်သည်။

OC-SORT သည် **Observation-Centric** approach ကို အသုံးပြု၍ Kalman Filter ၏ prediction တစ်ခုတည်းအပေါ် အလွန်အမင်းမှီခိုခြင်းကို လျှော့ချပြီး အမှန်တကယ်ရရှိထားသော observations များကို tracking နှင့် recovery လုပ်ငန်းစဉ်များတွင် ပိုမိုအရေးပါစေသည်။

## $\color{red}{\text{2. Main Components}}$

OC-SORT ၏ အဓိက components များမှာ အောက်ပါအတိုင်းဖြစ်သည်။

### $\color{cyan}{\text{2.1 Kalman Filter}}$

Kalman Filter သည် object တစ်ခု၏ လှုပ်ရှားမှုအခြေအနေကို ခန့်မှန်းရန် အသုံးပြုသည်။

- လက်ရှိ tracking state ကို အခြေခံ၍ နောက်တစ်ဆင့်တည်နေရာကို ခန့်မှန်းသည်။
- Detector မှ observation ရရှိပါက prediction ကို update လုပ်သည်။
- Object သည် ခဏတာပျောက်ကွယ်သွားပါက detection မရရှိသည့်အချိန်များတွင် prediction ကို ဆက်လက်လုပ်ဆောင်နိုင်သည်။

သို့သော် ရုတ်တရက် ဦးတည်ရာပြောင်းလဲမှု သို့မဟုတ် ကြာရှည်သော Occlusion များတွင် prediction error စုဆောင်းလာနိုင်သည်။

### $\color{cyan}{\text{2.2 OCM (Observation-Centric Momentum)}}$

OCM သည် object ၏ အမှန်တကယ်ရရှိထားသော observations များမှ လှုပ်ရှားမှုဦးတည်ရာကို အသုံးပြုပြီး Data Association ကို ပိုမိုကောင်းမွန်စေရန် ရည်ရွယ်သည်။

၎င်းသည် observed motion direction နှင့် candidate detection ၏ spatial relationship တို့မှ ရရှိသော directional consistency ကို Association Cost တွင် ထည့်သွင်းစဉ်းစားသည်။

ဥပမာ -

- Track A သည် ယခင် observations များအရ ညာဘက်သို့ ရွေ့လျားနေသည်။
- လက်ရှိ Frame တွင် candidate detections နှစ်ခု ရရှိလာသည်။
- OCM သည် candidate တစ်ခုစီ၏ association နှင့် ကိုက်ညီသော ဦးတည်ရာအချက်အလက်ကို ထည့်သွင်းစဉ်းစားနိုင်သည်။

ထို့ကြောင့် IoU သို့မဟုတ် spatial matching တစ်ခုတည်းကိုသာ အခြေခံခြင်းထက် ပိုမိုကောင်းမွန်သော association ပြုလုပ်နိုင်ရန် အထောက်အကူပြုသည်။

OCM သည် Kalman Filter ကို ဦးတည်ရာပြောင်းရန် တိုက်ရိုက်ညွှန်ကြားခြင်းမဟုတ်ဘဲ detection နှင့် track တို့ကို မှန်ကန်စွာချိတ်ဆက်နိုင်ရန် observed motion direction ကို ထပ်ဆောင်းအချက်အလက်အဖြစ် အသုံးပြုခြင်းဖြစ်သည်။

### $\color{cyan}{\text{2.3 OCR (Observation-Centric Recovery)}}$

OCR သည် Occlusion သို့မဟုတ် Detection Failure ကြောင့် unmatched ဖြစ်သွားသော Track များကို ပြန်လည်ချိတ်ဆက်နိုင်ရန် အသုံးပြုသော recovery mechanism ဖြစ်သည်။

ပုံမှန် association လုပ်ငန်းစဉ်တွင် Kalman Filter ၏ prediction သည် အမှန်တကယ်တည်နေရာနှင့် ဝေးကွာသွားပါက Track နှင့် Detection ကို မှန်ကန်စွာချိတ်ဆက်ရန် ခက်ခဲနိုင်သည်။

OCR သည် ထိုအခြေအနေတွင် ဒုတိယအကြိမ် association ပြုလုပ်ရန် ကြိုးစားသည်။

၎င်းသည် unmatched Track ၏ နောက်ဆုံးရရှိထားသော actual observation ကို reference အဖြစ် အသုံးပြုပြီး unmatched detection များနှင့် ပြန်လည်ချိတ်ဆက်ရန် ကြိုးစားသည်။

အဓိကရည်ရွယ်ချက်မှာ -

- Unmatched Track များကို ပြန်လည်စစ်ဆေးခြင်း။
- Last actual observation ကို အသုံးပြု၍ association ပြန်လည်ကြိုးစားခြင်း။
- Occlusion ပြီးနောက် မူလ Track ID ကို ပြန်လည်ထိန်းသိမ်းနိုင်ရန် အထောက်အကူပြုခြင်း။

### $\color{cyan}{\text{2.4 ORU (Observation-Centric Re-Update)}}$

ORU သည် ပျောက်ကွယ်သွားသော object တစ်ခုကို ပြန်လည်ချိတ်ဆက်နိုင်ပြီးနောက် Kalman Filter ၏ state estimation ကို ပြန်လည်ပြုပြင်ရန် အသုံးပြုသည်။

Occlusion ဖြစ်နေစဉ် Kalman Filter သည် actual observation မရရှိဘဲ prediction များကို ဆက်လက်လုပ်ဆောင်ရသောကြောင့် estimation error စုဆောင်းလာနိုင်သည်။

ORU သည် -

1. Occlusion မဖြစ်မီ ရရှိခဲ့သော နောက်ဆုံး actual observation ကို အသုံးပြုသည်။
2. Occlusion ပြီးနောက် ပြန်လည်ရရှိလာသော observation ကို အသုံးပြုသည်။
3. ထို observation နှစ်ခုကို endpoints အဖြစ်ထားပြီး ကြားကာလအတွက် virtual trajectory တစ်ခု တည်ဆောက်သည်။
4. ထို virtual trajectory ကို အသုံးပြုပြီး missing interval အတွင်း Kalman Filter ၏ state ကို ပြန်လည် update လုပ်သည်။

ဤနည်းလမ်းသည် Occlusion ကာလအတွင်း စုဆောင်းလာသော estimation error ကို လျှော့ချရန် ရည်ရွယ်သည်။

မှတ်ချက် - Virtual trajectory သည် object ၏ အမှန်တကယ်လမ်းကြောင်းကို အပြည့်အဝသိရှိထားခြင်းမဟုတ်ဘဲ ရရှိထားသော observations များအပေါ် အခြေခံ၍ ခန့်မှန်းတည်ဆောက်ထားခြင်းဖြစ်သည်။

## $\color{red}{\text{3. OC-SORT Workflow}}$

OC-SORT သည် အောက်ပါအဆင့်များအတိုင်း လုပ်ဆောင်သည်။

1. **Object Detection** - External Object Detector မှ Bounding Boxes နှင့် Confidence Scores များကို ရယူသည်။
2. **Kalman Prediction** - လက်ရှိ Track များ၏ နောက်တစ်ဆင့်တည်နေရာများကို ခန့်မှန်းသည်။
3. **Primary Data Association** - IoU နှင့် OCM မှရရှိသော directional consistency အပါအဝင် association information များကို အသုံးပြု၍ Track များနှင့် Detection များကို ချိတ်ဆက်သည်။
4. **Observation-Centric Recovery (OCR)** - Primary association တွင် unmatched ဖြစ်နေသော Track များနှင့် Detection များကို ပြန်လည်ချိတ်ဆက်ရန် ကြိုးစားသည်။
5. **Observation-Centric Re-Update (ORU)** - Track ပြန်လည်ရရှိပါက virtual trajectory ကို အသုံးပြုပြီး Kalman Filter ၏ missing interval state များကို ပြန်လည် update လုပ်သည်။
6. **Track Management** - Matched Track များကို update လုပ်ပြီး unmatched Detection များမှ Track အသစ်များကို စတင်နိုင်သည်။ သတ်မှတ်ထားသော အချိန်အတွင်း ပြန်လည်မတွေ့ရှိသော Track များကို ဖယ်ရှားသည်။

### $\color{cyan}{\text{3.1 Architecture Diagram}}$

```mermaid
flowchart TD
    A["Input Video"] --> B["External Object Detector"]
    B --> C["Bounding Boxes and Confidence"]
    C --> D["Kalman Filter Prediction"]
    D --> E["Primary Data Association"]
    C --> E
    E --> F["IoU and OCM"]
    F --> G{"Matched?"}
    G -->|Yes| H["Update Matched Tracks"]
    G -->|No| I["OCR Recovery"]
    I --> J{"Track Recovered?"}
    J -->|Yes| K["ORU Re-Update"]
    J -->|No| L["Track Management"]
    K --> L
    H --> L
    L --> M["Track IDs and Bounding Boxes"]
    
    classDef input fill:#DCEBFF,stroke:#2563EB,color:#172554
    classDef process fill:#E0F2FE,stroke:#0284C7,color:#082F49
    classDef observation fill:#DCFCE7,stroke:#16A34A,color:#14532D
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F
    classDef output fill:#E5E7EB,stroke:#6B7280,color:#111827
    
    class A,B,C input
    class D,E,F,I,K,H process
    class G,J decision
    class L,M output
```

## $\color{red}{\text{4. Example Scenario}}$

လူတစ်ဦးသည် Camera ရှေ့တွင် ညာဘက်သို့ လမ်းလျှောက်နေသည်ဟု ယူဆပါစို့။

- Frame 1 - Detector သည် လူတစ်ဦးကို တွေ့ရှိပြီး Track ID 1 သတ်မှတ်ပေးသည်။
- Frame 2 - Kalman Filter သည် နောက်တစ်ဆင့်တည်နေရာကို ခန့်မှန်းပြီး Detection နှင့် association ပြုလုပ်သည်။
- Frame 3 - လူသည် ရုတ်တရက် ဘယ်ဘက်သို့ ဦးတည်ရာပြောင်းသည်။ ယခင် velocity ကို အခြေခံထားသော Kalman prediction သည် အမှန်တကယ်တည်နေရာနှင့် ကွာဟလာနိုင်သည်။
- Frame 4 - လူသည် အခြားအရာဝတ္ထုတစ်ခုနောက်တွင် ကွယ်ပျောက်သွားသည်။ Kalman Filter သည် prediction ကို ဆက်လက်လုပ်ဆောင်သော်လည်း estimation error စုဆောင်းလာနိုင်သည်။
- Frame 5 - လူပြန်ပေါ်လာသောအခါ Kalman prediction နှင့် actual detection တို့သည် ဝေးကွာနေနိုင်သည်။
- OCR - Unmatched Track ကို last actual observation ကို reference အဖြစ်အသုံးပြုပြီး ပြန်လည်ချိတ်ဆက်ရန် ကြိုးစားသည်။
- ORU - Track ပြန်လည်ရရှိပါက missing interval အတွက် virtual trajectory တည်ဆောက်ပြီး Kalman Filter ကို ပြန်လည် update လုပ်သည်။

ထိုအပြင် OCM သည် observed motion direction ကို အသုံးပြု၍ association လုပ်ငန်းစဉ်တွင် directional consistency ကို ထည့်သွင်းစဉ်းစားပေးသည်။

## $\color{red}{\text{5. AI Model Integration}}$

OC-SORT ၏ မူလ implementation သည် Motion-Based Tracking algorithm ဖြစ်ပြီး Object Detection အတွက် Deep Learning Model တစ်ခုကို ကိုယ်တိုင်မပါဝင်ထားပါ။

ထို့ကြောင့် External Object Detector တစ်ခုနှင့် ပေါင်းစပ်အသုံးပြုနိုင်သည်။

### $\color{cyan}{\text{5.1 External Object Detector}}$

ဥပမာ -

- YOLO
- RT-DETR

ဤ Model များသည် Input Video Frame များမှ object များကို ရှာဖွေပြီး Bounding Boxes နှင့် Confidence Scores များကို ထုတ်ပေးသည်။

ထို့နောက် OC-SORT သည် ထို Detection များကို အသုံးပြုပြီး Multi-Object Tracking ပြုလုပ်သည်။

### $\color{cyan}{\text{5.2 Optional Appearance Model}}$

မူလ OC-SORT တွင် Deep Re-ID Model မလိုအပ်ပါ။

သို့သော် Appearance Feature များကို ထပ်မံပေါင်းစပ်အသုံးပြုလိုပါက Deep OC-SORT ကဲ့သို့သော extension များကို စဉ်းစားနိုင်သည်။

ထိုအခါ -

- Object Detector သည် Bounding Boxes များကို ထုတ်ပေးသည်။
- Appearance Model သည် Object များ၏ visual embeddings များကို ထုတ်ပေးသည်။
- OC-SORT ၏ Motion-Based Association နှင့် Appearance Similarity တို့ကို ပေါင်းစပ်အသုံးပြုနိုင်သည်။

ထို့ကြောင့် OC-SORT သည် Motion-Based Tracking မှ Appearance-Based Tracking သို့ တိုးချဲ့အသုံးပြုနိုင်သော architecture တစ်ခုဖြစ်သည်။

## $\color{red}{\text{6. Advantages}}$

- **Robust Motion Tracking** - Object များ၏ ဦးတည်ရာပြောင်းလဲမှုများတွင် observed motion direction ကို အသုံးပြုနိုင်သည်။
- **Improved Occlusion Recovery** - OCR သည် ပျောက်ကွယ်သွားသော Track များကို ပြန်လည်ချိတ်ဆက်နိုင်ရန် အထောက်အကူပြုသည်။
- **Reduced Estimation Error** - ORU သည် ပြန်လည်ရရှိလာသော observations များကို အသုံးပြုပြီး missing interval အတွင်း Kalman Filter ကို ပြန်လည် update လုပ်သည်။
- **No Mandatory Re-ID Model** - မူလ OC-SORT သည် appearance feature extractor မလိုအပ်ဘဲ Motion-Based Tracking ပြုလုပ်နိုင်သည်။
- **Online and Real-Time Tracking** - Frame များကို အစဉ်လိုက် process လုပ်နိုင်သော tracking approach ဖြစ်သည်။

## $\color{red}{\text{7. Limitations}}$

- **Severe Occlusion** - Object သည် ကြာရှည်စွာ ပျောက်ကွယ်နေပါက မူလ Track ကို ပြန်လည်ချိတ်ဆက်ရန် ခက်ခဲနိုင်သည်။
- **Similar Motion Patterns** - Object အများအပြားသည် တူညီသော ဦးတည်ရာနှင့် အမြန်နှုန်းဖြင့် ရွေ့လျားနေပါက Motion-Based Association သည် မလုံလောက်နိုင်ပါ။
- **Appearance Ambiguity** - မူလ OC-SORT တွင် Re-ID မပါဝင်သောကြောင့် အပြင်ပန်းဆင်တူသော object များကို ခွဲခြားရန် အခက်အခဲရှိနိုင်သည်။
- **Detection Dependency** - External Detector ၏ Detection Quality သည် Tracking Performance ကို သက်ရောက်စေသည်။
- **Camera Motion** - Camera ရွေ့လျားမှုကြောင့် object များ၏ apparent motion ပြောင်းလဲသွားပါက tracking ခက်ခဲနိုင်သည်။ မူလ OC-SORT သည် Camera Motion Compensation ကို အဓိက mechanism အဖြစ် မပါဝင်ထားပါ။

## $\color{red}{\text{8. Comparison with Previous Trackers}}$

| Algorithm | အဓိကနည်းလမ်း | အဓိကအားသာချက် |
|---|---|---|
| SORT | Kalman Filter + IoU + Hungarian Algorithm | ရိုးရှင်းပြီး မြန်ဆန်သည် |
| ByteTrack | Two-Stage Association | Low-Confidence Detection များကို အသုံးပြုနိုင်သည် |
| DeepSORT | Motion + Appearance Re-ID | Object Identity ကို ပိုမိုကောင်းမွန်စွာ ခွဲခြားနိုင်သည် |
| OC-SORT | Observation-Centric Motion Tracking | Nonlinear Motion နှင့် Occlusion ကြောင့် ဖြစ်ပေါ်သော tracking ပြဿနာများကို လျှော့ချနိုင်သည် |

## $\color{red}{\text{9. Conclusion}}$

OC-SORT သည် SORT ၏ Motion-Based Tracking approach ကို အခြေခံထားပြီး Observation-Centric Momentum, Observation-Centric Recovery နှင့် Observation-Centric Re-Update တို့ကို ထည့်သွင်းထားသော Multi-Object Tracking algorithm ဖြစ်သည်။

၎င်း၏ အဓိကအယူအဆမှာ Kalman Filter ၏ prediction တစ်ခုတည်းအပေါ် မှီခိုခြင်းထက် actual observations များကို အသုံးပြု၍ Association, Recovery နှင့် State Estimation တို့ကို ပိုမိုကောင်းမွန်စေရန် ဖြစ်သည်။

ထို့ကြောင့် Nonlinear Motion နှင့် Occlusion များကြောင့် ဖြစ်ပေါ်လာနိုင်သော Tracking Failure များကို လျှော့ချရန် အထောက်အကူပြုနိုင်သည်။

သို့သော် Appearance-Based Re-ID မပါဝင်သော မူလ OC-SORT သည် အလွန်ဆင်တူသော object များ သို့မဟုတ် ကြာရှည်သော Occlusion များတွင် အကန့်အသတ်ရှိနိုင်သည်။

## $\color{red}{\text{References}}$

1. Cao, J., Pang, J., Weng, X., Khirodkar, R., and Kitani, K. (2023). *Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking*. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR).
   - https://openaccess.thecvf.com/content/CVPR2023/html/Cao_Observation-Centric_SORT_Rethinking_SORT_for_Robust_Multi-Object_Tracking_CVPR_2023_paper.html
2. OC-SORT Official GitHub Repository:
   - https://github.com/noahcao/OC_SORT
3. Bewley, A., et al. (2016). *Simple Online and Realtime Tracking*. IEEE International Conference on Image Processing (ICIP).