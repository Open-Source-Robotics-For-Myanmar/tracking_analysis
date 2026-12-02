# $\color{#00c853}{\text{LightTrack: Finding Lightweight Neural Networks for Object Tracking via One-Shot Architecture Search}}$

## $\color{red}{\text{1. Introduction}}$

LightTrack သည် Single-Object Tracking (SOT) အတွက် ရည်ရွယ်ထားသော lightweight object tracking framework တစ်ခုဖြစ်သည်။ ၎င်း၏ အဓိကရည်ရွယ်ချက်မှာ tracking accuracy ကို ထိန်းသိမ်းထားနိုင်သည့်အပြင် computational cost နည်းပါးသော neural network architecture များကို ရှာဖွေဖန်တီးရန် ဖြစ်သည်။

သာမန် neural network architecture များကို developer များက ကိုယ်တိုင် design လုပ်ရသော်လည်း LightTrack သည် Neural Architecture Search (NAS) ကို အသုံးပြုပြီး သင့်လျော်သော architecture ကို အလိုအလျောက် ရှာဖွေသည်။

LightTrack သည် CVPR 2021 တွင် တင်ပြခဲ့သော research ဖြစ်ပြီး resource-constrained devices များတွင် object tracking ကို ပိုမိုထိရောက်စွာ လုပ်ဆောင်နိုင်ရန် ရည်ရွယ်ထားသည်။

## $\color{red}{\text{2. Single-Object Tracking (SOT)}}$

Object Tracking တွင် Single-Object Tracking နှင့် Multi-Object Tracking ဟူ၍ ခွဲခြားနိုင်သည်။

- **SOT:** ပထမဆုံး frame တွင် သတ်မှတ်ပေးထားသော target object တစ်ခုကို နောက်ဆက်တွဲ frames များတွင် ဆက်လက်ရှာဖွေသည်။
- **MOT:** Video အတွင်းရှိ object အများအပြားကို tracking လုပ်ပြီး object တစ်ခုချင်းစီအတွက် ID များ သတ်မှတ်ပေးသည်။

SORT, ByteTrack, DeepSORT နှင့် BoT-SORT တို့သည် MOT algorithms များဖြစ်သော်လည်း LightTrack သည် SOT framework ဖြစ်သည်။

## $\color{red}{\text{3. Siamese Tracking Architecture}}$

LightTrack သည် Siamese Tracking Framework ကို အခြေခံထားသည်။ Siamese Network တွင် architecture တူညီပြီး weights များကို share လုပ်ထားသော branches နှစ်ခု ပါဝင်သည်။

### $\color{cyan}{\text{3.1. Exemplar Image}}$

Exemplar Image သည် ပထမဆုံး frame မှ crop လုပ်ထားသော target object ၏ image ဖြစ်သည်။ ၎င်းသည် tracker အတွက် မည်သည့် object ကို ရှာဖွေရမည်ဆိုသည့် visual reference အဖြစ် အသုံးပြုသည်။

### $\color{cyan}{\text{3.2. Search Image}}$

Search Image သည် နောက်ဆက်တွဲ frame မှ target ရှိနိုင်သည့် ပိုမိုကျယ်ဝန်းသော search region ကို crop လုပ်ထားသည့် image ဖြစ်သည်။

Tracker သည် Exemplar Image နှင့် Search Image တို့ကို နှိုင်းယှဉ်ပြီး target ၏ တည်နေရာကို ရှာဖွေသည်။

### $\color{cyan}{\text{3.3. Siamese Backbone}}$

Siamese Backbone သည် Exemplar Image နှင့် Search Image တို့ကို input အဖြစ် လက်ခံသည်။

Backbone ၏ အဓိကတာဝန်မှာ raw image pixels များမှ visual features များကို extract လုပ်ရန်ဖြစ်သည်။

Branch နှစ်ခုသည် backbone architecture နှင့် weights များကို share လုပ်ထားသည်။ ထို့ကြောင့် image နှစ်ခုမှ ရရှိလာသော feature maps များကို တူညီသော feature representation အပေါ်တွင် နှိုင်းယှဉ်နိုင်သည်။

### $\color{cyan}{\text{3.4. Correlation Module}}$

Correlation Module သည် Exemplar Feature Map နှင့် Search Feature Map တို့ကို နှိုင်းယှဉ်သည်။

၎င်းသည် search region အတွင်းရှိ feature locations များနှင့် exemplar features များအကြား similarity ကို တွက်ချက်ပြီး correlation response များကို ထုတ်ပေးသည်။

Correlation response မြင့်မားသော နေရာများသည် target object ရှိနိုင်သည့် နေရာများဖြစ်သည်။

### $\color{cyan}{\text{3.5. Prediction Head}}$

Prediction Head တွင် branch နှစ်ခု ပါဝင်သည်။

- **Classification Branch:** Search region အတွင်းရှိ locations များကို target နှင့် background အဖြစ် ခွဲခြားသည်။
- **Regression Branch:** Target object ၏ bounding box ကို ခန့်မှန်းသည်။

ထို့ကြောင့် tracker သည် target ရှိသည့်နေရာကိုသာ ရှာဖွေခြင်းမဟုတ်ဘဲ bounding box ၏ တည်နေရာနှင့် အရွယ်အစားကိုပါ ခန့်မှန်းနိုင်သည်။

## $\color{red}{\text{4. Neural Architecture Search (NAS)}}$

Neural Architecture Search သည် neural network တစ်ခု၏ architecture ကို အလိုအလျောက် ရှာဖွေရွေးချယ်သည့် နည်းလမ်းဖြစ်သည်။

LightTrack ၏ အဓိက contribution သည် tracking accuracy နှင့် computational efficiency တို့အကြား သင့်လျော်သော balance ရရှိစေရန် Backbone နှင့် Head architectures နှစ်ခုလုံးကို ရှာဖွေခြင်းဖြစ်သည်။

### $\color{cyan}{\text{4.1. One-Shot NAS and Supernet}}$

One-Shot NAS တွင် candidate architectures အများအပြားကို Supernet တစ်ခုအတွင်း encode လုပ်ထားသည်။

Candidate architectures များသည် common components များအတွက် weights များကို share လုပ်နိုင်သည်။ ထို့ကြောင့် candidate တစ်ခုချင်းစီကို အစမှ ပြန်လည် train လုပ်ရန် မလိုအပ်ပါ။

LightTrack သည် training အတွင်း single-path uniform sampling ကို အသုံးပြုသည်။ Training iteration တစ်ခုစီတွင် random path တစ်ခုကို ရွေးချယ်ပြီး ထို path ၏ weights များကို update လုပ်သည်။

### $\color{cyan}{\text{4.2. Three Phases of LightTrack}}$

LightTrack ၏ architecture search process တွင် အဓိက phases သုံးခု ပါဝင်သည်။

#### $\color{orange}{\text{Phase 1: Pretraining Backbone Supernet}}$

ပထမအဆင့်တွင် Backbone Supernet ကို ImageNet dataset ဖြင့် pretrain လုပ်သည်။

ImageNet classification task မှတစ်ဆင့် backbone သည် image များအတွင်းရှိ general visual features များကို extract လုပ်နိုင်ရန် သင်ယူသည်။

ဤအဆင့်သည် tracking task အတွက် အခြေခံ feature extraction capability ကို ရရှိစေသည်။

#### $\color{orange}{\text{Phase 2: Training Tracking Supernet}}$

ဒုတိယအဆင့်တွင် pretrained Backbone Supernet ကို Tracking Supernet အဖြစ် အသုံးပြုပြီး tracking dataset ဖြင့် train လုပ်သည်။

Tracking Supernet တွင် အောက်ပါ components များ ပါဝင်သည်။

- Backbone Supernet
- Correlation Module
- Classification Head Supernet
- Regression Head Supernet

Training dataset တွင် Exemplar Images နှင့် Search Images များ ပါဝင်သည်။ Dataset အတွင်းရှိ ground-truth annotations များကို အသုံးပြုပြီး target ၏ မှန်ကန်သောတည်နေရာကို သတ်မှတ်နိုင်သည်။

Training အတွင်း အောက်ပါ loss functions နှစ်ခုကို အသုံးပြုသည်။

**1. Binary Cross-Entropy (BCE) Loss**

Classification Branch အတွက် အသုံးပြုသည်။ Target နှင့် background locations များကို မှန်ကန်စွာ ခွဲခြားနိုင်ရန် သင်ယူစေသည်။

**2. Intersection over Union (IoU) Loss**

Regression Branch အတွက် အသုံးပြုသည်။ Predicted Bounding Box နှင့် Ground-Truth Bounding Box တို့၏ overlap ကို တိုင်းတာပြီး localization accuracy ကို တိုးတက်စေသည်။

\[
IoU = \frac{Area\ of\ Intersection}{Area\ of\ Union}
\]

\[
L_{IoU} = 1 - IoU
\]

ထို့ကြောင့် BCE Loss သည် classification error ကို ကိုင်တွယ်ပြီး IoU Loss သည် bounding box localization error ကို ကိုင်တွယ်သည်။

အရေးကြီးသည်မှာ ImageNet pretraining တစ်ခုတည်းဖြင့် tracker သည် target matching နှင့် bounding box localization ကို မသင်ယူနိုင်သေးပါ။ ထို့ကြောင့် tracking dataset ဖြင့် Phase 2 ကို ဆက်လက် train လုပ်ရန် လိုအပ်သည်။

#### $\color{orange}{\text{Phase 3: Evolutionary Architecture Search}}$

တတိယအဆင့်တွင် trained Supernet ကို အသုံးပြုပြီး Evolutionary Algorithm ဖြင့် candidate architectures များကို ရှာဖွေသည်။

Search process တွင် အဓိကအားဖြင့် -

1. Candidate architectures များကို random initialization လုပ်သည်။
2. Tracking validation dataset ဖြင့် candidate များ၏ performance ကို evaluate လုပ်သည်။
3. Performance ကောင်းမွန်သော architectures များကို parent architectures အဖြစ် ရွေးချယ်သည်။
4. Mutation နှင့် crossover operations များမှတစ်ဆင့် candidate architectures အသစ်များ ဖန်တီးသည်။
5. Tracking accuracy နှင့် model complexity တို့ကို အခြေခံပြီး သင့်လျော်သော architecture ကို ရွေးချယ်သည်။

One-Shot NAS ၏ weight-sharing mechanism ကြောင့် candidate architectures များသည် trained Supernet မှ weights များကို inherit လုပ်နိုင်သည်။ ထို့ကြောင့် architecture တစ်ခုချင်းစီကို အစမှ ပြန်လည် train လုပ်ရန် မလိုအပ်ပါ။

## $\color{red}{\text{5. Tracking Dataset and Training Process}}$

LightTrack ကို training လုပ်ရန် tracker ကိုယ်တိုင် အရင် tracking လုပ်ထားရန် မလိုအပ်ပါ။

Training dataset များတွင် video sequences နှင့် ground-truth annotations များ ပါဝင်သည်။ လူသား annotators များ သို့မဟုတ် annotation tools များက frame တစ်ခုချင်းစီအတွင်း target object ၏ bounding box ကို ကြိုတင်သတ်မှတ်ပေးထားသည်။

Training အတွင်း -

1. Video sequence တစ်ခုမှ initial frame ကို ရွေးချယ်ပြီး target crop ကို Exemplar Image အဖြစ် အသုံးပြုသည်။
2. နောက်ဆက်တွဲ frame တစ်ခုမှ search region ကို Search Image အဖြစ် အသုံးပြုသည်။
3. Ground-truth annotations များကို အသုံးပြုပြီး classification labels နှင့် bounding box targets များကို ဖန်တီးသည်။
4. BCE Loss နှင့် IoU Loss တို့ဖြင့် Tracking Supernet ကို train လုပ်သည်။

ဤနည်းလမ်းသည် tracker ကို target ၏ appearance ကို မှတ်မိစေရုံသာမက နောက်ဆက်တွဲ frame များအတွင်း ထို target ကို ပြန်လည်ရှာဖွေနိုင်ရန် သင်ကြားပေးသည်။

## $\color{red}{\text{6. Actual Tracking Workflow (Inference)}}$

Architecture search ပြီးဆုံးသွားသောအခါ ရွေးချယ်ထားသည့် trained architecture ကို actual tracking အတွက် အသုံးပြုသည်။

Inference အတွင်း NAS ကို frame တစ်ခုချင်းစီအတွက် ပြန်လည်လုပ်ဆောင်ရန် မလိုအပ်ပါ။

Tracking workflow သည် အောက်ပါအတိုင်း ဖြစ်သည်။

1. Initial frame မှ target object ကို သတ်မှတ်သည်။
2. Target crop ကို Exemplar Image အဖြစ် ဖန်တီးသည်။
3. နောက်ဆက်တွဲ frame မှ Search Region ကို crop လုပ်သည်။
4. Siamese Backbone ဖြင့် feature maps များကို extract လုပ်သည်။
5. Correlation Module ဖြင့် feature maps များကို နှိုင်းယှဉ်သည်။
6. Classification Head မှ target confidence ကို ခန့်မှန်းသည်။
7. Regression Head မှ target bounding box ကို ခန့်မှန်းသည်။
8. နောက် frame များတွင် အဆိုပါ process ကို ထပ်မံလုပ်ဆောင်သည်။

ထို့ကြောင့် NAS သည် tracker architecture ကို ရှာဖွေရန်အတွက် အသုံးပြုပြီး selected architecture သည် actual video tracking ကို လုပ်ဆောင်သည်။

## $\color{red}{\text{7. Advantages and Limitations}}$

### $\color{cyan}{\text{7.1. Advantages}}$

- Neural Architecture Search ဖြင့် သင့်လျော်သော lightweight architecture ကို ရှာဖွေနိုင်သည်။
- Tracking accuracy နှင့် computational efficiency တို့ကို balance လုပ်နိုင်သည်။
- One-Shot NAS နှင့် weight sharing ကြောင့် candidate architectures များကို သီးခြားစီ train လုပ်ရန် မလိုအပ်ပါ။
- Resource-constrained devices များတွင် အသုံးပြုရန် သင့်လျော်သော tracker architectures များကို ရှာဖွေနိုင်သည်။
- Siamese tracking framework ကြောင့် initial target appearance ကို အသုံးပြုပြီး နောက်ဆက်တွဲ frames များတွင် target ကို ရှာဖွေနိုင်သည်။

### $\color{cyan}{\text{7.2. Limitations}}$

- Architecture search နှင့် Supernet training အတွက် computational resources လိုအပ်သည်။
- Tracking accuracy သည် training dataset နှင့် target appearance အပေါ် မူတည်သည်။
- Similar appearance ရှိသော objects များ၊ severe occlusion နှင့် target ပျောက်ဆုံးသွားသည့်အခြေအနေများတွင် tracking ခက်ခဲနိုင်သည်။
- SOT framework ဖြစ်သောကြောင့် object အများအပြားကို ID များဖြင့် တစ်ပြိုင်နက် tracking လုပ်ရန် မူလရည်ရွယ်ချက်မဟုတ်ပါ။
- Search လုပ်ထားသော architecture သည် deployment hardware နှင့် inference requirements များအပေါ် မူတည်ပြီး performance ကွာခြားနိုင်သည်။

## $\color{red}{\text{8. Comparison with Previous Tracking Algorithms}}$

| Algorithm | Tracking Type | Main Concept |
|---|---|---|
| SORT | MOT | Kalman Filter + IoU + Hungarian Algorithm |
| ByteTrack | MOT | High-confidence and low-confidence detection association |
| DeepSORT | MOT | Motion + Appearance Re-ID |
| OC-SORT | MOT | Observation-centric association and recovery |
| BoT-SORT | MOT | Camera Motion Compensation + Improved Association |
| LightTrack | SOT | Siamese Tracking + One-Shot NAS |

ယခင်လေ့လာခဲ့သော SORT, ByteTrack, DeepSORT, OC-SORT နှင့် BoT-SORT တို့သည် multiple objects များကို tracking လုပ်ရန် အဓိကထားသော်လည်း LightTrack သည် target object တစ်ခုကို tracking လုပ်ရန်နှင့် lightweight neural architecture ရှာဖွေရန် အဓိကထားသည်။

## $\color{red}{\text{9. Conclusion}}$

LightTrack သည် Siamese Tracking Framework နှင့် One-Shot Neural Architecture Search ကို ပေါင်းစပ်အသုံးပြုထားသော lightweight Single-Object Tracking framework ဖြစ်သည်။

၎င်း၏ အဓိကအားသာချက်မှာ Backbone နှင့် Head architectures များကို Supernet အတွင်း encode လုပ်ထားပြီး tracking accuracy နှင့် computational complexity တို့ကို အခြေခံကာ Evolutionary Search ဖြင့် သင့်လျော်သော architecture ကို ရှာဖွေနိုင်ခြင်းဖြစ်သည်။

LightTrack ၏ architecture search process တွင် Backbone Supernet pretraining, Tracking Supernet training နှင့် Evolutionary Search ဟူ၍ အဆင့်သုံးဆင့် ပါဝင်သည်။ Search ပြီးဆုံးသွားသောအခါ ရွေးချယ်ထားသော architecture ကို အသုံးပြုပြီး actual object tracking ကို လုပ်ဆောင်နိုင်သည်။

ထို့ကြောင့် LightTrack သည် resource-constrained devices များတွင် object tracking ကို ပိုမိုထိရောက်စွာ လုပ်ဆောင်နိုင်ရန် ရည်ရွယ်ထားသော architecture-search-based tracking approach တစ်ခုဖြစ်သည်။ 

## $\color{red}{\text{10. Flow Diagram}}$

```mermaid
flowchart TD
    A["ImageNet Dataset"] --> B["Backbone Supernet Pretraining"]

    C["Tracking Dataset<br/>Video + Ground Truth"] --> D["Exemplar and Search Image Pairs"]

    B --> E["Tracking Supernet Training"]
    D --> E

    E --> F["Siamese Backbone"]
    F --> G["Correlation Module"]
    G --> H["Classification Head"]
    G --> I["Regression Head"]

    H --> J["BCE Loss"]
    I --> K["IoU Loss"]

    J --> L["Trained Tracking Supernet"]
    K --> L

    L --> M["Evolutionary Architecture Search"]
    M --> N["Selected Lightweight Architecture"]

    N --> O["Actual Tracking / Inference"]

    O --> P["Initial Frame + Target Exemplar"]
    O --> Q["Current Frame + Search Region"]

    P --> R["Shared-Weight Siamese Backbone"]
    Q --> R

    R --> S["Feature Maps"]
    S --> T["Correlation Module"]
    T --> U["Prediction Head"]

    U --> V["Target Classification"]
    U --> W["Bounding Box Regression"]

    V --> X["Target Location"]
    W --> X

    X --> Y["Next Frame Tracking"]

    classDef data fill:#e3f2fd,stroke:#1565c0,color:#111
    classDef training fill:#e8f5e9,stroke:#2e7d32,color:#111
    classDef search fill:#fff3e0,stroke:#ef6c00,color:#111
    classDef inference fill:#e0f7fa,stroke:#00838f,color:#111
    classDef output fill:#f3e5f5,stroke:#7b1fa2,color:#111

    class A,C,D,P,Q data
    class B,E,F,G,H,I,J,K,L training
    class M,N search
    class O,R,S,T,U inference
    class V,W,X,Y output
```

## References:

1. Yan, B., Peng, H., Wu, K., Wang, D., Fu, J., & Lu, H. (2021). *LightTrack: Finding Lightweight Neural Networks for Object Tracking via One-Shot Architecture Search*. CVPR 2021. https://openaccess.thecvf.com/content/CVPR2021/papers/Yan_LightTrack_Finding_Lightweight_Neural_Networks_for_Object_Tracking_via_One-Shot_CVPR_2021_paper.pdf

2. Official implementation: https://github.com/researchmm/lighttrack

3. CVPR paper and publication information: https://www.microsoft.com/en-us/research/publication/lighttrack-finding-lightweight-neural-networks-for-object-tracking-via-one-shot-architecture-search/