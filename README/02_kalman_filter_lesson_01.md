# $\color{#00c853}{\text{Lesson 1 — Kalman Filter အခြေခံ}}$

ဒီဖိုင်က `./tracker_list.md` ထဲက ပထမဆုံးခြေလှမ်းကို အသေးစိတ် ရှင်းပြထားတာ။ AI မပါဘဲ tracking ရဲ့ state estimation ကို နားလည်ဖို့ ဖြစ်တယ်။

- ဖိုင်: `./README/02_kalman_filter_lesson_01.md`
- ဆက်စပ်ဖိုင်: `./tracker_list.md`, `./README/00_all_tracker_benchmark.md`

## $\color{red}{\text{ရည်ရွယ်ချက်}}$

- ရွေ့လျားနေတဲ့ ဘောက်စ်တစ်ခုကို ကိန်းဂဏန်းတွေနဲ့ ဖော်ပြတတ်ဖို့
- Predict နဲ့ Update က ဘာလုပ်လဲ နားလည်ဖို့
- P0, Q, R က ဘာကို ဆိုလဲ ခွဲခြားတတ်ဖို့

## $\color{red}{\text{လိုအပ်တာတွေ}}$

Lesson 1 အတွက် folder, venv, tracker download, dataset ဘာမှ မလိုဘူး။ စာရွက်ပေါ်မှာ တွက်လို့ရတယ်။

| အရာ | အခု လိုသလား | ဘာအတွက် |
|---|---|---|
| `./kalman_filter_testing/` | မလို | ကုဒ်စရေးချိန်မှ KF ကို တခြား tracker တွေနဲ့ ခွဲထားဖို့ |
| venv | မလို၊ Lesson 2 ကနေ လို | dependencies ခွဲထားပြီး version ပိန်ဖို့ |
| Tracker download | မလို၊ ဘယ်တုန်းကမှ မလို | Kalman က ကိုယ်ရေးတဲ့ math ပဲ။ SORT/ByteTrack ကို Lesson 5 မှာ ယူမယ် |
| Dataset | မလို၊ Lesson 6 မှ | Lesson 1 ကနေ 4 အထိ ကိန်းဂဏန်းအတုနဲ့ လေ့ကျင့်မယ် |

ကုဒ်စရေးချိန်မှာ တစ်ကြိမ်တည်း setup လုပ်ပါ —

```bash
cd "~/Desktop/Yu Y's Bookshelf/tracking_analysis"
# create or source virtual env
mkdir -p kalman_filter_testing/scripts kalman_filter_testing/results
python3 -m venv kalman_filter_testing/.venv
source kalman_filter_testing/.venv/bin/activate
pip install numpy
```

`pip install numpy` မရရင် မရပ်ပါနဲ့။ 4x4 matrix ကို nested list နဲ့ ရေးလို့ရတယ်။

## $\color{red}{\text{အဆင့် 1 — State နဲ့ Measurement}}$

```
state       x = [cx, cy, vx, vy]     (4 ခု)
measurement z = [cx, cy]             (2 ခု)
```

Velocity ကို တိုက်ရိုက် မတိုင်းဘူး။ နေရာပြောင်းပုံကနေ ခန့်မှန်းယူတာ။ Size ဖြစ်တဲ့ w, h ကို နောက်မှ SORT ထဲမှာ ထည့်မယ်။

## $\color{red}{\text{အဆင့် 2 — Motion model F နဲ့ H}}$

Constant velocity ယူဆချက် —

```
cx_t = cx_t-1 + vx_t-1 * dt
cy_t = cy_t-1 + vy_t-1 * dt
vx_t = vx_t-1
vy_t = vy_t-1
```

dt = 1 ဆိုရင် —

```
F = [ 1  0  1  0 ]        H = [ 1  0  0  0 ]
    [ 0  1  0  1 ]            [ 0  1  0  0 ]
    [ 0  0  1  0 ]
    [ 0  0  0  1 ]
```

F က ရှေ့ကို တွက်တာ။ H က 4 ခုထဲက တိုင်းလို့ရတဲ့ 2 ခုကို ရွေးတာ။

## $\color{red}{\text{အဆင့် 3 — Uncertainty P0, Q, R}}$

```
P0 = diag(1, 1, 10, 10)

Q = q * [ dt^4/4   0      dt^3/2   0    ]
        [   0    dt^4/4     0    dt^3/2 ]
        [ dt^3/2   0       dt^2    0    ]
        [   0    dt^3/2     0     dt^2  ]

R = r * I2 = [ r  0 ]
             [ 0  r ]
```

dt = 1, q = 0.01 ဆိုရင် Q = 0.01 * [[0.25, 0, 0.5, 0], [0, 0.25, 0, 0.5], [0.5, 0, 1, 0], [0, 0.5, 0, 1]] ရတယ်။

**အရေးကြီးတဲ့ ခွဲခြားချက်** — Q က P0 ကနေ မထွက်ဘူး။ Q က q နဲ့ dt ကနေ ထွက်တယ်။ P0 က စတင်တုန်းက ယုံကြည်မှုသာ ဖြစ်တယ်။

| သင်္ကေတ | ဘယ်က ထွက်လဲ | အဓိပ္ပာယ် |
|---|---|---|
| P0 | စတင်ချိန်မှာ ကိုယ်ရွေးတာ | ပထမဆုံး မသေချာမှု |
| Q | q, dt | တကယ့်လှုပ်ရှားမှု တစ်ဖရိမ်ချင်း ဘယ်လောက် လွဲလဲ |
| R | r | measurement ဘယ်လောက် ဆူညံလဲ |

## $\color{red}{\text{အဆင့် 4 — Predict နဲ့ Update}}$

Predict —

```
x- = F x
P- = F P F^T + Q
```

Update —

```
y  = z - H x-                 အသစ်ရတဲ့ အချက်အလက်
S  = H P- H^T + R             innovation covariance (2x2)
K  = P- H^T S^-1              Kalman gain (4x2)
x  = x- + K y
P  = (I - K H) P-
```

K က ယုံကြည်မှု ခလုတ်။ r ကြီးရင် K သေးပြီး prediction ကို ပိုယုံတယ်။ q ကြီးရင် K ကြီးပြီး measurement ကို ပိုယုံတယ်။ Update ပြီးရင် P ကျတယ်။ Measurement မရဘဲ predict ဆိုပြန်ရင် P ပြန်တက်တယ်။

## $\color{red}{\text{အဆင့် 5 — လေ့ကျင့်ခန်း}}$

ပေးထားတာ —

- dt = 1, q = 0.01, r = 1
- x0 = [0, 0, 1, 1], P0 = diag(1, 1, 10, 10)
- z = [2.2, 1.1]

ဒီ ၆ ခုကို အစဉ်လိုက် တွက်ပါ —

1. x- = F x0
2. P-[0,0]
3. y = z - H x-
4. S (2x2)
5. K (4x2)
6. x = x- + K y

<details>
<summary>အဖြေ စစ်ဆေးရန် — ဖွင့်ကြည့်ပါ</summary>

```
x-        = [1, 1, 1, 1]
P-[0,0]   = 11.0025
y         = [1.2, 0.1]
S         = [[12.0025, 0], [0, 12.0025]]
K         = [[0.916684, 0], [0, 0.916684],
             [0.833576, 0], [0, 0.833576]]
x updated = [2.100021, 1.091668, 2.000292, 1.083358]
```

P-[0,0] က 11 ထက် အနည်းငယ် ပိုနေတာ ပုံမှန်ပဲ။ Constant-velocity predict က position uncertainty ကို တိုးစေလို့။

</details>

## $\color{red}{\text{နောက်တစ်ဆင့်}}$

အဖြေ တိုက်ဆိုင်ပြီးရင် Lesson 2 ကို ဆက်ပါ — frame 5 ဆက်တိုက် run ပြီး P က update တိုင်း ဘယ်လိုကျ၊ predict တိုင်း ဘယ်လိုတက်လဲ ကြည့်မယ်။ ရလဒ်တွေကို `./README/00_all_tracker_benchmark.md` ထဲ မှတ်ပါ။

## $\color{red}{\text{References}}$

References:

- Kalman, R.E. (1960), A New Approach to Linear Filtering and Prediction Problems
- [Welch & Bishop, An Introduction to the Kalman Filter](https://www.cs.unc.edu/~welch/media/pdf/kalman_intro.pdf)
