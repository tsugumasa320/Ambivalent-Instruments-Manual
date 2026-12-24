# XFMN01

出力をつなぐだけで鳴り続ける音源です。金属的な響きから激しいノイズまで、つまみ 3 組で行き来できます。
{ .lead }

<div class="hero" markdown>
!panel
<div class="side" markdown>

<div class="facts" markdown>

| | |
|---|---|
| 種類 | 音源（FM シンセ） |
| 幅 | 16 HP |
| 音の高さ | 1 Hz〜1 kHz |
| 内蔵 | フィルター、ディレイ |
| 出力 | ステレオ。同時に鳴らせるのは 1 音 |

</div>

</div>
</div>

## まず鳴らす

!!! warning "最初から大きな音で鳴り続けます"
    つなぐ前に、ミキサーかスピーカーの音量を下げてください。止めるには、ケーブルを抜くか、ミキサーの音量を下げます。

1. **out L / out R** ((8)) を音声出力につなぎます。ブザーのような音が鳴り続ければ成功です。
2. **freq** と <u>**freq**</u> ((K)) を、どちらも少し左へ、3 時まで回します。音が 1 オクターブ近く低くなります。
3. **ratio** と <u>**ratio**</u> ((I)) を 9 時あたりへ。響きが派手になります。さらに少しずつ回すと、金属を叩いたような濁りが混ざります。
4. **mode** ((A)) を下へ倒すと、**wide**、**chaos** の順に荒れていきます。

## 下線つきは、2 つ目の音

中には、同じ仕組みで音を出す部分が 2 つ入っています。このマニュアルでは、それぞれを「声」と呼びます。下線なしの **index**・**ratio**・**freq** は 1 つ目の声で、主に左から聞こえます。下線つきの <u>**index**</u>・<u>**ratio**</u>・<u>**freq**</u> は 2 つ目の声で、主に右から聞こえます。

迷ったら、同じ名前の 2 本を同じ位置にそろえてください。1 つの音として扱えます。片方の **freq** だけ少しずらすと、左右に広がります。

## FM とは

聞こえない波で、聞こえる波を細かく揺らす音作りです。揺らすほど倍音（元の音に重なる高い成分）が増え、音が明るく、複雑になります。

!fig fm

考え方の図です。
{ .cap }

- **freq** ((K)) — 聞こえる音の高さ
- **index** ((G)) — 揺らす深さ
- **ratio** ((I)) — 揺らす波の速さ。**freq** の何倍かで決まる

!fig index

右のグラフで、尖った山が多いほど派手な音です。どれも **freq** は 220 Hz、**mode** は **pure**。実際のモジュールで測定。
{ .cap }

上の図の **index 0.1** の段で、ほとんど揺らしていないのに波が四角いのは、最後に必ず強い歪みが掛かるからです。丸い音にしたいときは **cutoff** ((L)) を左へ回します。

!!! tip "index を回しても変わらないとき"
    **ratio** が 2 ちょうどだと、**index** の効果はほとんど聞こえません。3 や、7.3 のような半端な値にしてください。

## 3 つのモード

**mode** ((A)) は、2 つの声が互いをどれだけ乱すかを選びます。

!fig modes

右のグラフで、尖った山が並ぶ **pure** は音程がはっきり聞こえます。山が消えてなだらかになった **wide** と **chaos** は、ノイズに近い音です。**freq** は 220 Hz、**mix** は 0、ほかは初期値。実際のモジュールで測定。
{ .cap }

| モード | 聞こえ方 | 向いている使い方 |
|---|---|---|
| **pure** | 音程がはっきりして、**ratio** の違いがよく分かる | メロディー、ベース、金属音 |
| **wide** | ノイズが混ざり、音程がぼやける | 厚くざらついた持続音 |
| **chaos** | 音程が定まらず、ばらばらに崩れる | 効果音、壊れた機械の音 |

## メロディーを弾く

!patch melody

1. シーケンサーの音程（V/Oct）を、**freq** と <u>**freq**</u> の**両方**の入力 ((5)) に送ります。
2. エンベロープ（音量の変化を作る信号）を **gain** 入力 ((3)) につなぎます。鳴りっぱなしが止まり、弾いたときだけ音が出ます。
3. ほかの音源と音程を合わせるには、2 本の **freq** をそれぞれ右クリックし、`261.63`（ドの高さ、Hz）と入力します。初期値の 440 Hz はラの音なので、そのままではずれて聞こえます。

## つまみ

| | 名前 | 働き | 範囲（初期値） |
|---|---|---|---|
| ((A)) | **mode** | 2 つの声の乱し方 | pure / wide / chaos（pure） |
| ((B)) | **Octaver** | **sub** は低い音を、**upper** は 1 オクターブほど上の音を重ねる | upper / bypass / sub（bypass） |
| ((C)) | **filter** | **lp** は高い音を、**hp** は低い音を削る。**bp** は一部の高さだけ残す | hp / bp / lp（lp） |
| ((D)) | **time** | ディレイ（やまびこ）の間隔。10 時より左は約 0.02 秒のまま変わらない。1 時半で 0.5 秒 | 0.02〜5 秒（0.02 秒） |
| ((E)) | **fb** | やまびこの繰り返しの多さ | 0〜0.95（0.3） |
| ((F)) | **mix** | やまびこの音量。原音は小さくならない | 0〜1（0.35） |
| ((G)) | **index** / <u>**index**</u> | 揺らす深さ | 0.1〜5（4 / 2） |
| ((H)) | **gain** | 最後の音量。上げすぎると歪む | −24〜+24 dB（0 dB） |
| ((I)) | **ratio** / <u>**ratio**</u> | 揺らす波の速さ。整数なら濁りにくく、半端な値だと金属的 | 0.1〜15 倍（1） |
| ((J)) | **Q** | **cutoff** 付近の強調。右ほどクセが強い | 0.2〜6（0.8） |
| ((K)) | **freq** / <u>**freq**</u> | 音の高さ | 1 Hz〜1 kHz（440 Hz） |
| ((L)) | **cutoff** | フィルターが効き始める高さ。9 時より左で大きく変わる | 200 Hz〜12 kHz（12 kHz） |

## 設定例

つまみを右クリックすると、数値を直接入力できます。

<div class="recipes" markdown>
<div class="recipe" markdown>
!shot metal
<div markdown>

### 金属の響き

低く唸る金属板のような持続音。エンベロープを短くすれば、鐘や打楽器になります。

<p class="set"><span class="chip"><b>time</b> 0.38 s</span><span class="chip"><b>fb</b> 0.55</span><span class="chip"><b>mix</b> 0.4</span><span class="chip"><b><u>index</u></b> 5</span><span class="chip"><b>ratio</b> 3.51</span><span class="chip"><b><u>ratio</u></b> 7.13</span><span class="chip"><b>freq</b> 110 Hz</span><span class="chip"><b><u>freq</u></b> 111.54 Hz</span><span class="chip"><b>cutoff</b> 2500 Hz</span></p>

次は 2 本の **ratio** を少しずつ。わずかな差で響きが変わります。

</div>
</div>

<div class="recipe" markdown>
!shot bass
<div markdown>

### 太いベース

2 つの声をほんの少しずらした、左右に広い低音です。

<p class="set"><span class="chip"><b>mix</b> 0</span><span class="chip"><b>index</b> 2</span><span class="chip"><b><u>ratio</u></b> 2</span><span class="chip"><b>freq</b> 55 Hz</span><span class="chip"><b><u>freq</u></b> 55.38 Hz</span><span class="chip"><b>Q</b> 1.5</span><span class="chip"><b>cutoff</b> 900 Hz</span></p>

明るくしたいときは **cutoff** を右へ。

</div>
</div>

<div class="recipe" markdown>
!shot machine
<div markdown>

### 壊れた機械

不規則にうごめく低いノイズが、ディレイで重なります。背景音に。

<p class="set"><span class="chip"><b>mode</b> chaos</span><span class="chip"><b>Octaver</b> sub</span><span class="chip"><b>time</b> 0.83 s</span><span class="chip"><b>fb</b> 0.7</span><span class="chip"><b>mix</b> 0.6</span><span class="chip"><b>index</b> 3</span><span class="chip"><b><u>index</u></b> 3</span><span class="chip"><b>freq</b> 55 Hz</span><span class="chip"><b><u>freq</u></b> 41.68 Hz</span><span class="chip"><b>Q</b> 2</span><span class="chip"><b>cutoff</b> 700 Hz</span></p>

**fb** を下げると見通しがよくなります。

</div>
</div>
</div>

## 端子

| | 名前 | 信号 |
|---|---|---|
| ((1)) | **time** 入力 | +1 V でつまみを 10 % 回したのと同じ |
| ((2)) | **mix** 入力 | +1 V で 0.1 増える |
| ((3)) | **gain** 入力 | 音量の開け閉め。0 V で無音、10 V で **gain** つまみの音量 |
| ((4)) | **cutoff** 入力 | +1 V で 400 Hz 上がる |
| ((5)) | **freq** / <u>**freq**</u> 入力 | V/Oct（+1 V で 1 オクターブ上がる）。上限 1 kHz |
| ((6)) | **ratio** / <u>**ratio**</u> 入力 | +1 V で 0.25 増える |
| ((7)) | **index** / <u>**index**</u> 入力 | +1 V で 2 増える |
| ((8)) | **out L / out R** | オーディオ出力 |

## 困ったとき

- **音が止まらない** — 鳴り続けるのが正常です。弾いたときだけ鳴らすには、エンベロープを **gain** 入力 ((3)) につなぎます。
- **gain 入力につないだら音が消えた** — この入力は 0 V で無音になります。0〜10 V の信号を送ってください。
- **メロディーが途中から上がらない** — 音の高さは 1 kHz が上限です。**freq** を下げて、低い音域で使ってください。
- **片方の声だけ音程が変わる** — V/Oct は **freq** と <u>**freq**</u> の両方につなぎます。
