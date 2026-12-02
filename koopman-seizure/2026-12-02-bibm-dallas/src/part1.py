# Part 1 of the deck (cover to KSNet overview), v3 after his slide by slide notes of 2026-11-30.
# exec'd by build.py so it shares the helpers. Speaker notes are the full script, written for listeners new to the field.


def withbg(script, items):
    """speaker notes: the spoken script, then background for rehearsal (not said aloud), in Chinese"""
    return f'<p>{script}</p><hr><p><b>背景（排练用，不用念）</b></p><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

BG1 = ['数据：CHB-MIT 患儿 chb01 的 03 号文件，只用 T8-P8 一个通道（右侧颞部），降采样到 64 Hz、滤到 1 到 25 Hz，取发作开始前 10 秒到后 10 秒，播放速度 2.5 倍，一轮约 8 秒，循环。', '三根轴：x(t)、x(t − 78 ms)、x(t − 156 ms)，即“现在的值”和“5 个、10 个采样点之前的值”。这叫延迟嵌入（Takens 1981）：只用一个通道的现在和过去，就能重建系统动力学的形状。', '灰色小团：发作前，信号不规则、幅度小。橙色大环：发作时约 3 Hz 的强节律，轨迹被拉成近似重复的大环（极限环）。黑线和圆点是“当前时刻”，底部时间线的播放头与它同步，右上角显示离发作开始的秒数。', '为了画面清楚，信号做了轻度平滑，极端值用 tanh 压缩过，所以这是示意图，不做定量解读。旋转只是为了看出三维。', '和方法的关系：用信号的过去值做坐标，就是最简单的 lift。第 8 页的实时演示正是在这种延迟坐标上拟合 K、读特征值。', '可能被问“为什么 78 ms”：5 个采样点，约为 3 Hz 节律周期的四分之一，这样环能张开。选别的延迟形状会变，但“正常是一团、发作是大环”的对比不变。']
BG2 = ['50 million：WHO 癫痫事实清单（2024 年 2 月 7 日）原话 “Around 50 million people worldwide have epilepsy”。近 80% 的病人在中低收入国家。', '1 in 3：Chen, Brodie, Liew, Kwan, JAMA Neurology 2018。格拉斯哥一家癫痫中心，1795 名 1982 到 2012 年开始用药的病人，至少随访 2 年。研究结束时 63.7% 已一年以上无发作，其余三分之一以上仍在发作。第一种药控制住 50.5%，第二种再加 11.6%，第三种再加 4.4%，之后所有药合计只加约 2%。作者结论：二十年来十几种新药没有改善总体结果。', '3×：WHO 原话是 “up to three times higher than for the general population”，是“最高可达 3 倍”，讲的时候不要说成“就是 3 倍”。', '引语：Kuhlmann 等，Nature Reviews Neurology 2018 综述原话，照片是 Levin Kuhlmann。照片里戴脑电帽的人来自 Wikimedia Commons（Chris Hope，CC BY 2.0）。', '橙框里的急救药：一般指起效快的苯二氮䓬类（如鼻喷咪达唑仑），属于临床常识，报告里没有引文献，被追问时如实说。', '可能被问“病人真想要预警吗”：Schulze-Bonhage 等 2010 年问卷（德国、葡萄牙门诊难治病人）：兴趣很高，更看重别漏报，喜欢短的预警窗口，但很少人愿意长期戴脑电电极。这一点可以顺势接上 Casey 的可穿戴。']
BG3 = ['上面的曲线不是单一通道：8 个双极通道（FP1-F7、F7-T7、T7-P7、P7-O1、FP2-F8、F8-T8、T8-P8、P8-O2），滤到 1 到 40 Hz，每 10 秒算一次 line length（相邻采样差的绝对值平均，代表信号抖得多厉害），再把 8 个通道取平均，画成一个点。', '时间：chb01 的 01、02、03 三个文件接起来约 3 小时（11:42 开始），发作在 03 号文件第 2996 秒，约 14:33。最右边高高的竖线就是发作。', '阶段定义沿用论文，也就是 Shoeb 2009 和 CHB-MIT 的惯例：发作前期是发作前 30 分钟。发作间期要离任何发作至少 30 分钟、离下一次发作至少 1 小时。发作前 1 小时到 30 分钟这段两边都不算（“not used”）。', '30 分钟只是惯例，不是生理规律。业界几种看法：几秒（闭环电刺激打断发作）、几分钟到半小时（停下、坐下、吃药）、几小时（Litt 等 2001 年 Neuron，5 个病人发作前 7 小时、2 小时、50 分钟就有变化）、几天（Baud 等 2018 年多日节律，Proix 等 2021 年 Lancet Neurology 预报明天发作概率，验证组 157 人中 66% 优于随机水平）。', '阶段划分没有定论：发作前期 10 到 60 分钟都有人用，发作间期有人要求离发作 1 小时、有人 4 小时。定义不同，分数就没法直接比，这也是第二部分要讲评估方式的原因之一。', 'A：01 号文件第 1500 秒起的 10 秒，离发作 2 小时 25 分钟。B：03 号文件第 1796 秒起的 10 秒，离发作 20 分钟。都是同样 8 个通道的原始波形。我特意挑了幅度接近的两段（最大约 95 和 118 微伏），免得观众靠“哪个波大”来猜。', '“肉眼看不出”是对这两段的观察，不是统计结论。讲的时候先问“哪段是发作前 20 分钟”，停两三秒再点击揭晓。', '为什么 A 和 B 看起来不一样（照实讲，这正是要讲的陷阱）：A 的活动量（line length）约 21.6，B 约 10.9，差一倍。A 落在三小时曲线左边很活跃的一段（可能醒着、有动作或肌电），B 落在安静的一段。很多人会因为“B 安静”猜对，但安静和活跃反映的是脑状态，不是发作前的变化。换一个时段，活跃的那段完全可能是发作前。模型同样会被这种状态差别骗到，这也是下一页“模型可能学会睡眠而不是发作”和假发作时间检验的伏笔。']
BG6 = ['特征值是什么：线性的 K 有一些特殊“方向”（模式），K 作用在这些方向上时不会改变方向，只是乘上一个数 λ，这个数就是特征值。所以每个模式各自独立地演化：每往前一步，就乘一次 λ。', 'λ 一般是复数，可以写成 λ = r · e^(iθ)：r 是它到圆心的距离（半径），θ 是它和横轴的夹角。乘一次 λ，等于幅度乘 r、相位转 θ。这个模式随时间的样子就是 r 的 k 次方乘 cos(θk)，即右边那条曲线；灰色包络线是 ±r 的 k 次方。', '半径 r 决定命运：r < 1 在圆内，越来越小，比如 0.93 就是每步剩 93%，大约 10 步衰减一半；r = 1 在圆上，不增不减，一直持续；r > 1 在圆外，越来越大，不稳定。', '角度 θ 决定快慢：每步转 θ，转满一圈（2π）就是一个周期，所以每 2π/θ 步振荡一次。换成频率：f = θ ÷ 2π × 采样率。脑电每秒 256 个采样时，θ = 0.35 约等于 14 Hz。', '为什么圆下面还有一个淡色的点：K 是实数矩阵，复数特征值总是成对出现，λ 和它关于横轴的镜像（共轭），两个合起来才是一个实数的振荡。所以 10 个特征值通常是 5 对，就是 5 种节律。', '很多特征值：真实的 K 有很多特征值，信号就是所有模式的叠加，各有各的频率和衰减（最后一次点击演示）。读 Koopman 谱，就是读“有哪些节律、各自多快、能持续多久”。和傅里叶的区别：傅里叶只给频率，相当于假设所有 r = 1；Koopman 和 DMD 的特征值同时给出频率和衰减。', '和癫痫的关系：发作时出现一个很强、很持久的节律，对应的特征值会跑到圆周附近（r 接近 1）；正常背景是很多衰减得快的模式，特征值都在圆内。下一页在真实脑电上演示。KSNet 的“模式选择”就是按 θ 换算的频率来挑选模式。', '这页的操作：四次点击依次是：在圆上（持续）、在圆外（增长）、角度变大（更快）、加入几个特征值（叠加）。橙色点可以用鼠标拖，现场可以请观众看着拖。', '“为什么只有一个特征值”：K 是一个 n×n 的矩阵，就有 n 个特征值。这一页为了讲清楚，先只看一对（一个加它的镜像），右上角显示一个对应的 2×2 矩阵 K，拖动时矩阵和特征值一起变。注意：K 的元素不等于特征值，特征值要用 eig(K) 算出来。这里的 K 是“旋转加缩放”矩阵在一个斜坐标系里的样子（K = S·R·S⁻¹，S = [[1, 0.6], [0.2, 1]]），特征值和 R 相同。之前版本直接显示标准形式 [[a, −b], [b, a]]，元素正好就是特征值的实部和虚部，数学没错，但看起来像“K 就是特征值”，所以换掉了。最后一次点击换成 6×6 的 K，6 个特征值，信号是它们的叠加。', '一个能手算的例子：K = [[0.85, −0.31], [0.31, 0.85]]，特征值是 0.85 ± 0.31i，半径 √(0.85² + 0.31²) ≈ 0.90，角度 arctan(0.31/0.85) ≈ 0.35。这种“旋转加缩放”的矩阵就是一对复特征值的标准形式。', 'DMD 怎么从数据算特征值：把记录排成两个矩阵，X = [x1, x2, …, x(m−1)]，X′ = [x2, x3, …, xm]，找一个 K 让 X′ ≈ K X（最小二乘），即 K = X′ X⁺（伪逆）。实际计算先对 X 做截断 SVD，X ≈ U Σ V*，得到小矩阵 Ã = U* X′ V Σ⁻¹，Ã 的特征值就是 DMD 特征值，模式是 X′ V Σ⁻¹ W（W 是 Ã 的特征向量）。', '单通道的情况（第 8 页演示）：一个通道只有一个数，就把最近 10 个值叠成一个状态向量（延迟嵌入），K 是 10×10 的矩阵（伴随矩阵形式），10 个特征值就是一个 10 阶自回归模型多项式的根，我们在浏览器里直接求根。', 'Koopman 和 DMD 的关系：Koopman 算子本身作用在“所有观测函数”上，是无穷维的。实际中只能选有限个观测函数，在它们上面近似成一个有限矩阵：选恒等函数就是 DMD，选一组手工字典函数叫 EDMD，用神经网络学出观测函数就是深度 Koopman（Lusch 2018）和 KSNet。', 'KSNet 里：K 是一个可学习的 16×16 实数矩阵（论文 k = 16，各通道共用），所以有 16 个特征值，训练完用 eig(K) 求出，再换成连续时间 μ = log λ / Δt，频率 = |Im μ| / 2π，衰减率 = Re μ。论文图 3 画的就是这些特征值的衰减率和频率。', '真实数据的完整例子（chb01 03 号文件，8 个通道，滤到 1 到 25 Hz，降到每秒 64 个采样，取 4 秒）：第 1 步，每个时刻的 8 个电压组成一个 8 维向量 x(t)，4 秒就是 256 个这样的向量。第 2 步，排成“现在”X（8×255）和“下一步”X′（8×255）。第 3 步，找一个 8×8 的矩阵 K，让所有时刻都尽量满足 x(t+1) ≈ K·x(t)，最小二乘解是 K = X′·X⁺。K 的第 i 行第 j 列表示“通道 j 现在的值对通道 i 下一步的值贡献多少”。', '第 4 步，对 K 求特征值：K 本身不是特征值，特征值是从 K 算出来的 8 个数（解 det(K − λI) = 0，numpy 的 eig）。每个特征值配一个特征向量，即 8 个通道上的一种固定空间分布（一个模式）。沿着这个分布，K 的作用只是乘上 λ。', '实际算出的结果。发作前（2960 到 2964 秒）：8 个特征值的半径都在 0.71 到 0.85 之间，频率 0 到 4.8 Hz，都衰减得很快。发作中（3005 到 3009 秒）：最大的一对是 0.951 ± 0.162i，半径 0.964，约 1.7 Hz，接近单位圆，说明出现了一个很持久的节律。这就是“发作时特征值跑向圆周”的真实例子。', '和几页演示的关系：第 6 页为了讲清楚，用一个 2×2 的 K 只看一对特征值。真实的 8 通道 K 是 8×8，有 8 个特征值。第 8 页只用 1 个通道，就把最近 10 个值叠成状态，K 是 10×10。KSNet 先用编码器把 23 个通道映射到潜空间，再学一个 16×16 的 K，求它的 16 个特征值。', '容易误会的一点：4 秒不是合并成一个，而是一个时间点一个向量。每秒 64 个采样，4 秒就是 256 个时间点，每个时间点的 8 个电压组成一个向量 x(1)、x(2)……x(256)，相邻两个配成一对（现在、下一步），共 255 对。一个 K 要同时兼顾这 255 对，所以用最小二乘。为什么要一段：K 有 64 个未知数，每对只给 8 个方程，至少要 8 对，越多越稳；又不能太长，因为假设这段时间里规则不变。第 8 页就是让 4 秒窗口每 0.5 秒滑动一次，重新算 K 和特征值。', '右上角 K 和特征值怎么对上：这里的 K 是“旋转加缩放”的 2×2 矩阵 [[r cosθ, −r sinθ], [r sinθ, r cosθ]]。r = 0.93、θ = 0.35 时就是 [[0.87, −0.32], [0.32, 0.87]]。它的特征值是 0.87 ± 0.32i，这个复数的长度是 √(0.87² + 0.32²) = 0.93，也就是 persistence；角度是 arctan(0.32/0.87) = 0.35，也就是频率。0.35 × 256 ÷ 2π ≈ 14.3 Hz。圆上浅色的点是共轭的那个 0.87 − 0.32i，实矩阵的复特征值总是成对出现，两个点合起来才是一个实的振荡。真实的 K 一般不会长成这么规整的样子，元素看不出特征值，要算 eig 才知道。']
BG5b = ['统一用语（他定的）：第 6 页讲清楚“角度对应频率、半径对应持续度（persistence）”之后，后面只说频率和持续度，不再说角度和半径。持续度就是半径 r 本身，含义是这个节律每一步保留下来的比例：0.93 表示每步剩 93%。两者完全相同，不用换算，越接近 1 越持久；等于 1 永远持续，大于 1 增长。之前试过“衰减率”（= −ln r × 采样率），但它和半径方向相反，要多想一步，所以不用。论文图 3 用的是 decay rate，被问到时说：衰减率越低，就是持续度越高。如需更直观的时间：半衰期 = ln 0.5 / ln r 个采样点，0.74 约 36 毫秒，0.92 约 130 毫秒，所以“持续 3.5 倍”。', '圆上每个点的含义（他问过）：圆上的点是特征值，不是特征向量。特征向量是这个模式在 3 个通道上的分布（哪个电极参与得多），不画在圆上。特征值 λ = r·e^(iθ)，模式每过一个采样点（1/64 秒）就乘一次 r、转一个角度 θ。', 'r（离圆心多远）= 节律被“敲一下”之后能响多久，像敲钟的余音。半衰期 = ln 0.5 / ln r 个采样点：r = 0.74 约 2.3 个采样点（约 36 毫秒）衰减一半，r = 0.92 约 8.2 个采样点（约 130 毫秒），所以“持续 3.5 倍”。r 越接近 1 越接近“一旦开始就停不下来”。', 'θ（偏离横轴的角度）= 振荡快慢。转满一圈 2π 是一个周期，频率 f = θ/(2π) × 64 Hz。λ2 的 θ 从约 3.5° 变到 5.6°，即 0.6 Hz 到 1.0 Hz。λ1 在横轴上，θ = 0，不振荡。', '动画为什么分两步：第三下只改 r（向外走，角度不变），第四下只改 θ（转动，阴影扇形就是角度增加的部分）。真实变化是两者同时发生，分开是为了看清楚。角度变化本身很小（约 2°），不放大和涂色就看不出来。', '变化的物理含义：向外走 = 原来一冒头就消失的节律现在能持续，即神经元群开始同步、反复放电，形成自我维持的节律，这是发作的特征。角度变大 = 节律变快一点。但只用 3 个通道，频率估得粗，讲的时候不强调频率的具体数值。λ1 几乎不动：不振荡的慢成分没怎么变，变化集中在节律上。', '这一页就是“K 怎么来、特征值怎么来”的真实算例。数据：chb01 03 号文件，3 个通道（FP1-F7、FP2-F8、T8-P8），滤到 1 到 25 Hz，每秒 64 个采样，取两个 4 秒窗口：发作前（2960 秒起）和发作中（3005 秒起）。', '第 1 步：一个时间点一个向量。每个时间点 3 个电极各有一个电压，组成 x(t)。4 秒 = 256 个时间点，相邻配成 255 对（现在、下一步）。页面上橙色竖线标出一个时刻 t，下面写着它的 3 个数。', '第 2 步：找一个 3×3 矩阵 K，让 255 对都尽量满足 x(t+1) ≈ K·x(t)，最小二乘解 K = X′·X⁺。这就是 DMD。K 的第 i 行第 j 列：通道 j 现在的值对通道 i 下一步的贡献。发作前的 K 对角线是 0.91、0.72、0.74，说明每个通道主要由自己的上一刻决定。', '第 3 步：对 K 求特征值（eig），3×3 矩阵有 3 个特征值，页面上分开列出。发作前：λ1 = 0.89（实数，不振荡，r = 0.89）；λ2 = 0.74 + 0.05i、λ3 = 0.74 − 0.05i（互为镜像，r 都是 0.74，频率都约 0.6 Hz）。发作中：λ1 = 0.87（实数）；λ2、λ3 = 0.91 ± 0.09i（r = 0.92，约 1.0 Hz，靠近圆周）。', '要说实话的地方：只用 3 个通道、直接拿电压当观测函数，频率估得很粗（这里约 1 Hz，而单通道延迟嵌入看到的发作节律约 3 Hz）。这正是为什么要“提升”：用更多、更好的观测函数（延迟值或神经网络学出来的坐标），K 才能描述得更准。这一页只为了讲清楚计算流程。', '生成脚本：src/make_chb01_3ch.py，数字可以复现。', '为什么 3 个特征值只有两种 r：K 全是实数，复数特征值必然和它的镜像（共轭）成对出现，两者到圆心距离相同、频率相同。3 是奇数，所以至少有 1 个实数。实数特征值只缩放不旋转，是不振荡的缓慢成分；一对镜像复数合起来才是一个真实的振荡（节律）。', '“3 个特征值意见不一样怎么办”：它们不是在投票，而是各管一部分。信号可以拆成 3 个模式的叠加：x(t) = c1·λ1^t·v1 + c2·λ2^t·v2 + c3·λ3^t·v3，其中 v 是特征向量（3 个通道上的固定分布），c 是这个模式在当前信号里占多少。每个特征值只描述它自己那个模式会怎么演化。要用它们做判断，常见三种做法：只看主导的那个（半径最大，或能量最大，第 8 页演示就是跟踪能量最大的节律）；把所有特征值都当特征交给分类器；或者像 KSNet 那样按频率给模式加权，学出哪些该保留（模式选择），再交给分类器。']
BG5 = ['“linear”的意思：不管现在处在什么状态，往前一步都用同一个 K、同一种乘法规则。两个性质：输入翻倍，输出也翻倍；两个状态加起来往前走，等于各自往前走再相加（叠加原理）。', '生活例子。线性：银行存款固定利率 5%，明年 = 1.05 × 今年，存多少都一样。非线性：池塘里的鱼，鱼少时繁殖快，鱼多了抢食物反而减少，明年 = 增长率 × 今年 × (1 − 今年/容量)，规则随现在的鱼数而变。', '线性的好处：往前 n 步就是乘 n 次 K。K 可以拆成互不干扰的模式，每个模式每步只乘上自己的特征值 λ，所以 |λ| 决定增长还是衰减，角度决定振荡多快（下一页演示）。非线性系统没有这样的整体拆法，也就没有一组可以读的特征值。', 'Koopman 的诀窍是换坐标。最简单的例子：x(t+1) = x(t)² 是非线性的（有平方），但看 z = log x，就变成 z(t+1) = 2·z(t)，线性了。系统没变，只是换了观察它的坐标，这叫 lift（提升）。Koopman 1931 年证明总能找到这样的新坐标（可能要很多个，甚至无穷多个）。实际中只能找有限个，所以是“近似线性”。', 'KSNet 里的编码器 φ 就是用神经网络自动学这组坐标，让脑电在新坐标里尽量满足 z(t+1) = K·z(t)。页面左边弯曲线代表原始脑电（非线性），中间方块代表 lift 之后的 z，箭头上的 K 表示每一步都乘同一个矩阵。', '时间线里的数字：2021 年 Li 等原话 “Fragility predicts 43 out of 47 surgical failures, with an overall prediction accuracy of 76% compared with the accuracy of clinicians at 48% (successful outcomes).” 2010 年 Schmid 的 DMD 用一次奇异值分解（SVD）从数据里求 K。2016 年 Bingni Brunton 等把 DMD 用到人的皮层脑电上，找到睡眠纺锤波网络。', '为什么要读特征值（被问时这样答）：一，K 一旦线性，任何信号都能写成 x(t) = Σ c_i φ_i λ_i^t，也就是几个节律的叠加，每个特征值 λ_i 就是一个节律，角度是频率，半径（persistence）是这个节律能持续多久，特征值一列出来，系统的全部时间行为就读完了。二，K 的数值本身取决于选了哪组提升坐标，换一组坐标 K 的每个元素都变，但特征值不变，所以特征值才是系统本身的性质，可以在不同时间窗、不同病人之间比较。三，16 个特征值就是一个很短、能解释的特征向量，发作前如果某个节律变得更持久或频率移动，就体现在特征值上，KSNet 就是把这些特征值当作分类特征。四，它和临床语言对得上：频率对应脑电的频带（delta、theta、alpha 等），持续性对应节律有多稳。', '公式里除了特征值的另外两样（被问时这样答）：x(t) = Σ c_i φ_i λ_i^t。φ_i 是特征向量，也叫模态（mode），说的是这个节律在哪里、长什么样：哪些坐标参与、各占多大、相位差多少。c_i 是振幅，等于 V⁻¹ x(0)，说的是此刻这个节律有多强。一句话：λ 管什么节律、多快多久，φ 管在哪里，c 管现在有多强。为什么 KSNet 只读 λ：一，我们的 φ 活在学出来的 16 维提升空间里，不直接对应电极，解释不了在哪个脑区；二，特征向量的长度和正负号可以任意缩放，不唯一，难以跨病人比较；三，c 随每个窗口的起点变，噪声大。别人用 φ 的例子：Brunton 2016 用 DMD 的模态在颅内电极上画出睡眠纺锤波网络，Adam Li 2021 的 neural fragility 用的也是电极空间里的 A 矩阵。φ 里还藏着第 16 页讲的非正规信息（模态不正交），这正是我们没读、值得以后探索的部分。']
BG4 = ['2003 卡片，Andrzejak、…、Lehnertz（Phys. Rev. E）：提出“替代发作时间”检验（surrogate seizure times），后来也叫假发作时间检验。照片是 Klaus Lehnertz，波恩小组的资深作者。', '这个检验怎么做（页面上不再画图，被问时口头解释）：模型会在某些时刻报警。先对照真实发作打分：5 次发作里有 4 次前面有报警。再把发作时间换成假的：同样那几天，整体平移几个小时，报警一个不动，重新打分，只有 1 次碰上。', '判断标准：真实发作上的成绩必须明显好于假发作时间上的成绩。如果两者差不多，说明报警和发作本身无关，模型抓到的是别的规律，比如每天固定时间报警，而病人恰好多在夜里发作。论文里的做法是生成很多组假时间，看真实成绩是否超过绝大多数假成绩，相当于统计检验里的零假设。', '为什么重要：原文那句 “In none of these works, however, the performance of the seizure prediction statistics is tested against a null hypothesis, an otherwise ubiquitous concept in science.”，意思是当时的预测论文都没有和“碰巧”做比较。', '2007 卡片，Mormann、Andrzejak、Elger、Lehnertz（Brain）综述：1990 年代和千禧年前后的研究大多结果乐观，但后来更严格的评估重复不出来。原文：“While most of the studies published in the 1990s and around the turn of the millennium yielded rather promising results, more recent evaluations could not reproduce these optimistic findings.”', '2013 卡片，Cook 等（Lancet Neurology），照片是 Mark Cook（墨尔本 St Vincent’s 医院神经科主任）：NeuroVista 植入式预警设备的首次人体试验，2010 到 2011 年在墨尔本三家中心给 15 名药物难治病人植入颅内电极，长期在家佩戴。先收集数据训练个人算法，达到标准才进入预警阶段。标准是：高风险警报的敏感度超过 65%，并且好于随机事件的偶然预测。11 人达到标准，敏感度 65% 到 100%；3 人没达到；1 人因不良反应提前取出。4 个月时焦虑、抑郁、生活质量等量表没有显著改善。15 人中出现 11 起设备相关不良事件，其中 2 起严重（设备移位、血清肿）。经费来自 NeuroVista 公司。说明的意思：在人身上长期预警是可行的，但只对部分病人有效，需要开颅植入电极，病人的生活质量还没看到改善。', '2016 卡片，Kuhlmann 等（Brain 2018 总结），照片是 Levin Kuhlmann（比赛组织者）：Melbourne University AES MathWorks NIH Seizure Prediction Challenge，在 kaggle.com 举办，646 人、478 支队伍，提交一万多个算法。数据来自 NeuroVista 试验中预测效果最差的那几位病人的长期颅内脑电，任务是区分 10 分钟的发作前片段和发作间期片段。最佳成绩 AUC 0.81，在更大的留出数据上只下降 6.7%。作者结论：临床有意义的预测可能适用于比原先以为更多的病人，而且不同病人最适合的算法不同，需要个体化。', '2016 那个 0.81 是否算解决了：没有。AUC 0.81 的意思是随机抽一段发作前片段和一段发作间期片段，模型给前者打分更高的概率是 81%。这是排序能力，不等于报警好用。发作前时段在全天里只占很小一部分，即使排序不错，按阈值报警时误报也会很多，病人会长时间处在警报中。而且这是植入颅内电极、每个病人有长期数据的条件下，换成头皮脑电、新病人会更难。所以卡片上写的是 still far from a reliable alarm。', '常被问的疑问：“模型只输入脑电，不输入时间，这个检验有什么意义？”回答：脑电本身就带着时间信息。睡着和醒着的脑电完全不同（睡眠纺锤波、慢波）；住院监测期间会逐天减药，脑电随之变化；电极阻抗、伪迹、记录设备状态也随时间漂移。很多病人的发作偏在夜里或特定状态下。于是模型可能学会的是“现在是不是在睡觉”或“这是哪一段录音”，而不是“快要发作了”，分数照样很好看。', '假发作时间怎么揭穿它：把发作整体平移整天，夜里发作的假时间还在夜里。一个只认“睡没睡”的模型在假时间上照样命中，真假分数差不多，就露馅了。真正读到发作前变化的模型，换到假时间就不灵了。', '我们自己的证据（第二部分会讲）：同一病人两段都没有发作的录音，脑电模型也能以 AUC 0.72 把它们分开，几乎和“发作前对发作间期”的 0.75 一样。说明片段分类很大程度上在认录音，不在认发作前状态。在 SWEC 上一个周期模型真实发作 0.556，假发作 0.563，优势来自昼夜节律。', '教训 1：任何“能预测”的说法都要打败假发作时间。第二部分的严格检验照此执行，结果会推翻很多看起来很好的分数，包括我们自己的。', '教训 2：Lopes da Silva 等 2003 年 IEEE TBME 原话：吸引子从发作间期的形状逐渐变形为发作期的形状，这种情况下发作“可能可以”在早期被预见。原文是 “possibly may be anticipated”，语气很谨慎，不要讲成“一定能”。吸引子就是封面那张图里轨迹绕着走的形状，灰团和橙环就是两个吸引子。', '这一页的作用：教训 2 解释为什么要用动力学模型，下一页 Koopman 出场。教训 1 是伏笔，结果之后回收。', 'AUC 0.81 为什么不够（算一笔账）：设病人每 3 天发作 1 次，发作前 30 分钟只占全部时间的约 0.7%。按常见的双正态假设，AUC 0.81 时如果要抓到 3/4 的发作（敏感度 75%），正常时段里约 28% 会被误报，相当于每天约 6.7 小时处在警报中，真警报只占约 2%，每 1 次真警报配约 50 次假警报。退到只抓一半发作，仍有约 11% 的时间在报警，每天约 2.6 小时。病人很快就不再理会警报。另外三点：AUC 只衡量排序，不看阈值和误报率；这是颅内电极、已有大量数据的老病人，换成头皮脑电和新病人会更差；而且是片段级打分，不是按时间顺序的真实预警。可以口头说：at 0.81, to catch three of four seizures, the alarm is on about a quarter of the day.', '卡片上为什么写 simplified task（被问时展开）：一是 AUC 不受两类比例影响，发作前占 1% 还是 50%，分数一样，等于按平衡二分类在算；二是片段是挑过的，发作前取发作前约一小时内的片段，平时取远离发作的片段，模糊时段不用，每段单独打分，没有时间顺序，也不管报警持续多久；三是同一批病人训练和测试，每人有几个月颅内记录，信号比头皮干净。真实使用的问题是在连续一整天里何时该响，难得多。注意：我们论文里的 KSNet 也是片段级、按片段切分的设定（第 11 页 the easiest setting），所以不要把 Kaggle 讲得太差，后半部分的严格设计正是为补这个。']
# 1. cover: real EEG around a seizure in delay coordinates, turning slowly (demos.js REG.attractor)
SLIDES.append(f'''<section class="cover">
  <div class="cv-left">
    <div class="cv-kicker">IEEE BIBM 2026 · Session S3, Biomedical Signal Analysis</div>
    <h1><span class="cv-small">KSNet: Learning Interpretable</span><span class="cv-big">Koopman</span><span class="cv-small">Spectral Representations for EEG Seizure Prediction</span></h1>
    <div class="cv-rule"></div>
    <div class="cv-author"><b>Siji Chen, Yanshen Sun, Zhiqian Chen, Chang-Tien Lu</b><br>Presented by Zhiqian Chen</div>
    <div class="cv-logos"><img src="figs/logos/virginia-tech.svg" alt="Virginia Tech" style="height:46px"><img src="figs/logos/rit.svg" alt="Rochester Institute of Technology" style="height:40px"></div>
  </div>
  <div class="demo" data-demo="attractor" style="left:750px;top:56px;width:510px;height:580px"></div>
  <div class="cv-cap">Real EEG, 10 s before to 10 s after onset, plotted against its own past.<br>Gray: the brain before onset. Orange: the seizure takes over.</div>
  <aside class="notes">{withbg('Good morning. The shape on the right is real. It is twenty seconds of scalp EEG from a child, ten before the seizure and ten after, sped up, and each point is the signal plotted against its own recent past. The gray tangle is the brain before the seizure. The large orange loops are the seizure. Same brain, same electrode, a completely different dynamical regime. Our paper asks whether a model of these dynamics can tell, half an hour ahead, that the brain is on its way from gray to orange. Casey just showed prediction from wearables. I stay with EEG.', BG1)}</aside>
</section>''')

# 2. why it matters
g = ''
cols3 = [('50', 'million', ['people in the world', 'live with epilepsy'], ['WHO, 2024']),
         ('1 in 3', '', ['still have seizures after', 'trying drug after drug'], ['1,795 patients followed 30 years', 'Chen et al., JAMA Neurol. 2018']),
         ('3×', '', ['up to 3 times the risk', 'of dying early'], ['WHO, 2024'])]
for k, (num, unit, cap, src) in enumerate(cols3):
    x = k * 292
    g += T(x, 78, num, 84, 400, INK) + (T(x + 104, 78, unit, 26, 400, INK) if unit else '') + L(x, 96, x + 180, 96, ACC, 3)
    g += ''.join(T(x, 130 + j * 26, s_, 22, 400, INK) for j, s_ in enumerate(cap))
    g += ''.join(T(x, 192 + j * 19, s_, 14.5, 400, INK2) for j, s_ in enumerate(src))
g += IMG(800, 0, 320, 250, 'figs/photos/eeg-recording-cap.jpg', 4, align='xMidYMid')
g += T(800, 274, 'Scalp EEG reads the brain’s electrical', 16, 400, INK2) + T(800, 294, 'activity through the skin.', 16, 400, INK2)
g += F(0, IMG(0, 262, 84, 84, Q['burden']['img'], 4)
       + quote(118, 290, ['An overwhelming majority of people with epilepsy regard', f'the {kw("unpredictability of seizures")} as a major issue.'], Q['burden']['who'], 23))
g += F(1, keybox(0, 404, 1120, f'A {kw("30 minute warning")} means: stop driving, sit down, take a rescue drug. EEG is where it can come from.', 21))
slide('Seizures strike without warning | Fifty million people live with epilepsy, and for most the worst part is not knowing when', SVG(g), mark='Why it matters',
      ref='WHO, Epilepsy fact sheet 2024 | Chen, Brodie, Liew, Kwan, JAMA Neurol. 2018 | Kuhlmann et al., Nat. Rev. Neurol. 2018 | Photo: Chris Hope, CC BY 2.0',
      notes=withbg('Start with why this matters. Fifty million people in the world live with epilepsy, according to the World Health Organization. Medication is the first line of treatment, but a Glasgow cohort that followed 1,795 patients for thirty years found that more than one in three still have seizures, however many drugs they try. And people with epilepsy carry up to three times the risk of dying early compared with everyone else. Click. Ask patients what hurts most, and the answer is surprising. Not the seizure itself, but not knowing when it will come. You cannot plan to drive, to swim, to carry your baby down the stairs. Click. Now imagine a warning thirty minutes ahead. Pull over. Sit down. Take a fast acting drug. Call someone. The only signal that watches the brain directly, second by second, is EEG, electrodes on the scalp like in this photo. That is why we try to predict seizures from EEG.', BG2))

# 3. the task, on real data
D3 = json.load(open(os.path.join(HERE, 'chb01_3h.json')))
ons = D3['onset']; tEnd = D3['strip'][-1][0] + 5
g = ''
sx0, sx1, sy0, sh = 0, 1120, 52, 80
def SX(t): return sx0 + t / tEnd * (sx1 - sx0)
g += R(SX(0), sy0, SX(ons - 3600) - SX(0), sh, SLATE, 0, 'fill-opacity="0.09"')
g += R(SX(ons - 1800), sy0, SX(ons) - SX(ons - 1800), sh, ACC, 0, 'fill-opacity="0.16"')
g += T(SX(0) + 8, sy0 - 10, 'inter-ictal: more than 1 h before', 17, 600, SLATE)
g += T((SX(ons - 3600) + SX(ons - 1800)) / 2, sy0 - 10, 'not used', 15, 400, INK2, 'middle')
g += T(SX(ons) - 6, sy0 - 10, 'pre-ictal: the last 30 min', 17, 600, ACC_T, 'end')
g += T(330, sy0 - 10, 'curve: EEG activity, mean line length of 8 channels per 10 s', 14, 400, INK2)
g += T(0, 6, f'Why 30 min: the {kw("convention of CHB-MIT studies")} (Shoeb 2009). Others warn seconds ahead to trigger stimulation, or forecast risk days ahead (Proix et al. 2021).', 15.5, 400, INK2)
pts_ = ' '.join(f'{SX(t):.1f},{sy0 + sh - min(v, 12) / 12 * (sh - 6):.1f}' for t, v in D3['strip'])
g += f'<polyline points="{pts_}" fill="none" stroke="{INK2}" stroke-width="1"/>'
g += L(SX(ons), sy0 - 4, SX(ons), sy0 + sh + 4, INK, 2) + T(SX(ons) + 6, sy0 + 16, 'seizure', 16, 600, INK)
g += L(sx0, sy0 + sh, sx1, sy0 + sh, AXIS, 1)
for k in range(0, 6):
    t = ons - k * 1800
    lab = ['onset', '−30 min', '−1 h', '−1.5 h', '−2 h', '−2.5 h'][k]
    g += L(SX(t), sy0 + sh, SX(t), sy0 + sh + 5, AXIS, 1) + T(SX(t), sy0 + sh + 23, lab, 15, 400, INK2, 'middle')
# two clips
ca, cb = D3['clip']['inter'], D3['clip']['pre']
tA, tB = 0 + ca['t'] + 5, 7210 + cb['t'] + 5
def clip_svg(x0, w, y0, clip):
    out = ''
    for c in range(8):
        yc = y0 + c * 24 + 12; v = clip['uV'][c]; n = len(v)
        out += f'<polyline points="' + ' '.join(f'{x0 + j / (n - 1) * w:.1f},{yc - max(-130, min(130, u)) * 0.085:.1f}' for j, u in enumerate(v)) + f'" fill="none" stroke="{INK2}" stroke-width="0.7"/>'
    return out
pan = T(0, 205, 'Which 10 seconds come 20 minutes before the seizure?', 22, 600, INK) + T(498, 205, '(raw EEG, the same 8 channels)', 16, 400, INK2)
for lab, x0, tt, clip in (('A', 0, tA, ca), ('B', 600, tB, cb)):
    pan += C(SX(tt), sy0 + sh, 5, INK) + T(SX(tt), 180, lab, 18, 600, INK, 'middle')
    pan += T(x0, 256, lab, 30, 600, INK) + clip_svg(x0 + 40, 480, 228, clip)
g += F(0, pan)
g += F(1, T(40, 444, 'inter-ictal, 2 h 25 min before', 19, 600, SLATE) + T(640, 444, 'pre-ictal, 20 min before', 19, 600, ACC_T)
       + T(0, 470, 'They look different, but busy vs quiet is the brain state, not a warning. Eyes and models are easily tricked.', 18, 400, INK))
slide('The task: flag the 30 minutes before a seizure | From EEG alone, tell those 30 minutes apart from the rest of the day', SVG(g), mark='The task',
      ref='CHB-MIT chb01, files 01 to 03 | Shoeb, PhD thesis, MIT 2009 | Proix et al., Lancet Neurol. 2021 | Goldberger et al., PhysioNet, Circulation 2000',
      notes=withbg('What does predicting mean in practice? This is three real hours from one patient in the CHB-MIT database, a child recorded at Boston Children’s Hospital. The gray line is how active the EEG is, one value every ten seconds. On the right is the seizure, the tall spike. By convention, the last thirty minutes before it, in orange, are called pre-ictal. Anything more than an hour away is inter-ictal, the normal background. The half hour in between is left out, because it is ambiguous. Why thirty minutes? It is not a law of the brain. It is the convention of studies on this database, going back to Shoeb in 2009, and it matches what a patient can do with a warning: stop, sit down, take a drug. Other groups aim much shorter, a few seconds, to trigger a brain stimulator, or much longer, like Proix and colleagues in 2021, who forecast tomorrow’s seizure risk from multi-day cycles, like a weather forecast. Notice that the activity line gives no visible warning in the orange zone. Click. Here are two ten second pieces, eight channels each. One is from two and a half hours before the seizure, the other from twenty minutes before. Which is which? Take a second. Click. B is the pre-ictal one. Many of you probably guessed it, because the two look different: A is busy, B is quiet. But this is where we get tricked. Look where A comes from, the busy stretch on the left of the strip, maybe the patient was awake and moving. Busy versus quiet is the state of the brain, not a warning of the seizure. On another day the busy piece could be the pre-ictal one. A model can be tricked in exactly the same way. That is the task: for every ten second segment, from EEG alone, find the half hour before a seizure, without being fooled by the state of the brain.', BG3))

# 4. the field: two lessons
g = ''
cards = [('2003', 'figs/people/klaus-lehnertz.jpg', 'Andrzejak, ..., Lehnertz · Phys. Rev. E', 'Set the bar', ['Must beat fake', 'seizure times']),
         ('2007', 'figs/people/florian-mormann.jpg', 'Mormann et al. · Brain', 'Did not replicate', ['Early wins failed', 'stricter tests']),
         ('2013', 'figs/people/mark-cook.jpg', 'Cook et al. · Lancet Neurol.', 'Can work, for some', ['Implant worked', 'for 11 of 15,', 'needs surgery']),
         ('2016', 'figs/people/levin-kuhlmann.jpg', 'Kuhlmann et al. · Brain 2018', 'Better, not solved', ['478 teams, best', 'AUC 0.81, but on', 'a simplified task'])]
g += T(0, 6, 'HARD: EARLY CLAIMS DID NOT HOLD UP', 16, 600, INK2, 'start', 'letter-spacing="1.5"') + L(0, 18, 560, 18, AXIS, 2)
g += F(0, T(580, 6, 'SOME HOPE, BUT NOT RELIABLE YET', 16, 600, ACC_T, 'start', 'letter-spacing="1.5"') + L(580, 18, 1150, 18, ACC, 2))
for k, (yr, img, who, verdict, ls) in enumerate(cards):
    x = k * 290; hope = k >= 2
    inner = T(x, 62, yr, 34, 400, ACC_T) + T(x + 92, 60, verdict, 22, 600, ACC_T if hope else INK)
    inner += IMG(x, 80, 120, 120, img, 4)
    inner += ''.join(T(x + 134, 112 + j * 28, s_, 20, 400, INK) for j, s_ in enumerate(ls))
    inner += T(x, 224, who, 15, 400, INK2)
    g += inner if k < 2 else F(k - 2, inner)
les = R(0, 262, 540, 204, GROUP) + R(0, 262, 7, 204, AXIS, 0)
les += T(28, 298, 'WHAT IT TAUGHT 1 · THE TEST', 16, 600, INK2, 'start', 'letter-spacing="1.5"')
les += T(28, 350, 'Prediction is easily fooled.', 30, 600, INK)
les += T(28, 396, 'Models can learn sleep, not seizures.', 21, 400, INK2) + T(28, 430, 'They must beat fake seizure times.', 21, 400, INK2)
les += R(580, 262, 540, 204, KEYBG) + R(580, 262, 7, 204, ACC, 0)
les += T(608, 298, 'WHAT IT TAUGHT 2 · THE MODEL', 16, 600, ACC_T, 'start', 'letter-spacing="1.5"')
les += TI(608, 346, '“the attractor gradually deforms …', 24) + TI(608, 380, f'the seizure {kw("possibly may be anticipated")}”', 24)
les += T(608, 430, 'Lopes da Silva et al., IEEE TBME 2003', 16, 400, INK2)
g += F(2, les)
slide('Can anyone do it? Not reliably, not yet | Twenty years of attempts to flag the 30 minutes before a seizure', SVG(g), mark='The field',
      ref='Andrzejak et al., Phys. Rev. E 2003 | Mormann et al., Brain 2007 | Cook et al., Lancet Neurol. 2013 | Kuhlmann et al., Brain 2018 | Lopes da Silva et al., TBME 2003',
      notes=withbg('So, can anyone do this, flag the half hour before a seizure? People have tried for twenty years. The short answer: not reliably, not yet. The history comes in two halves. The first half says it is hard. In 2003 Andrzejak, Lehnertz and colleagues in Bonn proposed a simple check: a real predictor must do better on the true seizure times than on fake ones. That set the bar. In 2007 Florian Mormann reviewed the field, and in his words, the early optimistic results could not be reproduced. So the first lesson from history: many claims did not survive. Click. The second half gives some hope, but it is still hard. In 2013 Mark Cook and colleagues in Melbourne implanted a warning device in 15 people. For 11 of them the warnings met the criteria. So prediction is possible, but only for some patients, and only with electrodes inside the head. Click. In 2016 Levin Kuhlmann and colleagues ran a Kaggle contest: 478 teams, more than ten thousand models. The best AUC was 0.81. Good progress, but on a simplified task: hand picked ten minute clips, sorted into two classes, with the ambiguous hours left out. AUC ignores how rare the pre-ictal time is. In a real day, at 0.81, catching three of four seizures would keep the alarm on about a quarter of the day. Far from an alarm a patient can rely on. So back to our question: after twenty years, nobody can yet flag the half hour reliably. Click. But the attempts taught two lessons. First, prediction is easily fooled. A model can learn whether the patient is asleep, or which recording it is looking at, and score well without seeing any seizure coming. So it must beat fake seizure times. Second, the model. Fernando Lopes da Silva described a seizure as a transition of a nonlinear system: the brain’s attractor slowly deforms from the normal one into the seizure one, and when that happens gradually, the seizure may be anticipated. So we need a model of the dynamics that we can actually read. That is where Koopman comes in.', BG4))

# 5. Koopman: why and how practical
g = ''
g += T(0, 18, 'EEG state x(t)', 19, 600, INK) + P('M0,100 C20,30 45,30 60,95 S95,150 110,70 S150,20 170,110', INK2, 2)
g += T(0, 172, 'nonlinear, hard to read', 16, 400, INK2)
g += arrow(190, 90, 262, 90) + T(226, 78, 'lift φ', 17, 400, INK2, 'middle')
g += T(282, 18, 'Lifted state z(t) = φ(x(t))', 19, 600, INK)
for j, s_ in enumerate(['z(t)', 'z(t+1)', 'z(t+2)']):
    g += R(282 + j * 104, 62, 72, 54, GROUP) + T(318 + j * 104, 97, s_, 21, 400, INK, 'middle', 'font-style="italic"')
    if j < 2:
        g += arrow(356 + j * 104, 89, 384 + j * 104, 89) + T(370 + j * 104, 80, 'K', 16, 600, ACC_T, 'middle')
g += T(282, 150, 'one step forward is one matrix:', 17, 400, INK) + TI(282, 174, 'z(t+1) = K z(t)', 19, ACC_T)
g += T(0, 214, 'Linear: the same K at every step, so its eigenvalues describe it all.', 19, 600, INK)
bq = R(640, 0, 480, 226, KEYBG, 3) + R(640, 0, 7, 226, ACC, 0)
bq += T(664, 32, 'WORKED EXAMPLE', 15, 600, ACC_T, 'start', 'letter-spacing="1.5"')
NX = [690, 800, 910, 1040]
for row, (vals, col, lab, verdict) in enumerate([(['2', '4', '16', '256'], INK, 'x(t+1) = x(t)²', 'nonlinear: squares'),
                                                 (['1', '2', '4', '8'], ACC_T, 'z = log x (base 2):  z(t+1) = 2 z(t)', 'linear: ×2')]):
    y = 86 + row * 86
    for k, v in enumerate(vals):
        bq += T(NX[k], y, v, 30, 600 if row else 400, col, 'middle')
        if k < 3:
            bq += arrow(NX[k] + 26, y - 10, NX[k + 1] - 30, y - 10, ACC if row else INK2)
    bq += T(664, y + 30, lab, 18, 400, INK2 if not row else ACC_T, 'start', 'xml:space="preserve"') + T(1100, y + 30, verdict, 18, 600, INK if not row else ACC_T, 'end')
g += F(0, bq)
tl = T(0, 260, 'From theory to practice', 17, 600, INK2) + L(0, 296, 1120, 296, RULE, 1.5)
nodes = [('1931', [], ['B. O. Koopman', 'invents the operator,', 'theory only (PNAS)']),
         ('2005', ['igor-mezic'], ['Igor Mezić:', 'its spectrum can be', 'computed from data']),
         ('2010', ['peter-schmid'], ['Peter Schmid: DMD,', 'K from data with', 'one SVD']),
         ('2016', ['bingni-brunton'], ['B. Brunton et al.:', 'DMD on human ECoG,', 'sleep spindle networks']),
         ('2018', ['nathan-kutz', 'steven-brunton'], ['Lusch, Kutz, Brunton:', 'a deep autoencoder', 'learns the lift']),
         ('2021', ['adam-li'], ['Li et al.: DMD on iEEG', 'predicts 43 of 47', 'surgical failures'])]
for k, (yr, ph, ls) in enumerate(nodes):
    x = k * 190; ours = False
    tl += C(x + 5, 296, 5.5, ACC if ours else INK2) + T(x, 286, yr, 21, 600 if ours else 400, ACC_T)
    for j, p_ in enumerate(ph):
        tl += IMG(x + j * 50, 308, 46, 46, f'figs/people/{p_}.jpg', 3)
    if not ph:  # no public photo of Koopman: a tile with the operator symbol instead
        tl += R(x, 308, 46, 46, KEYBG, 3, f'stroke="{TINT}"') + TI(x + 23, 343, 'K', 32, ACC_T, 'middle')
    tl += ''.join(T(x, 384 + j * 21, s_, 15.5, 600 if (ours or j == 0) else 400, ACC_T if ours else INK) for j, s_ in enumerate(ls))
tl += T(190 * 5, 452, '76% accuracy, clinicians 48%', 14, 400, INK2)
g += F(1, tl)
slide('Koopman (1931): the right view makes dynamics linear | Watch well chosen functions of a nonlinear system, and one step forward becomes one matrix', SVG(g), mark='The idea',
      ref='Koopman, PNAS 1931 | Mezić, Nonlinear Dyn. 2005 | Schmid, J. Fluid Mech. 2010 | Brunton et al., J. Neurosci. Methods 2016 | Lusch, Kutz, Brunton, Nat. Commun. 2018 | Li et al., Nat. Neurosci. 2021',
      notes=withbg('Here is the tool. The EEG is a nonlinear system, and nonlinear systems are hard to read. In 1931 the mathematician Bernard Koopman had an idea: do not follow the state itself, follow functions of the state. Choose those functions well, we call it lifting, and moving one step forward in time becomes a single matrix multiplication. z at t plus one equals K times z at t. Linear. And a linear K has eigenvalues, which, as you will see on the next slide, are rhythms we can read. Click. A tiny example. Take a system that squares its value every step: 2, 4, 16, 256. That is nonlinear. Now look at it through a different function, the logarithm base two: 1, 2, 4, 8. In these coordinates every step is just times two. The system did not change, only how we look at it. Koopman showed that such coordinates always exist, though we may need many of them. Once the rule is a single multiplication, everything is easy: predict any number of steps ahead, and read off its eigenvalues. Why eigenvalues? Each one is a rhythm: how fast it turns and how long it lasts. Together they describe the whole behavior of the system. And unlike the raw numbers in K, they do not change when we pick different coordinates, so we can compare them across time and across patients. Click. How did it become practical? Koopman’s paper was pure theory. In 2005 Igor Mezić showed that the spectrum can be computed from data. In 2010 Peter Schmid gave us dynamic mode decomposition, DMD, which gets K from recorded data with a single singular value decomposition. In 2016 Bing Brunton and colleagues ran DMD on human brain recordings and found sleep spindle networks. In 2018 Lusch, Kutz and Brunton let a deep autoencoder learn the lift. And in 2021 Adam Li and colleagues used DMD on intracranial EEG to find where seizures start, predicting 43 of 47 surgical failures, 76 percent accuracy against 48 for clinicians. So the tool is mature, and it already works on brain recordings. Next, how to read one eigenvalue.', BG5))

# 6. what one eigenvalue means (demos.js REG.eig)
g = T(0, 430, 'λ = r · e^(iθ): every step the mode is multiplied by r (persistence) and turned by θ (frequency).', 16, 400, AXIS)
slide('Each eigenvalue of K is one rhythm | Its angle gives the frequency, its radius the persistence', SVG(g), mark='The idea, live',
      html_=demo('eig', 0, 0, 1130, 385) + steps(4),
      ref='Computed live in the browser',
      notes=withbg('What is an eigenvalue, concretely? Take one eigenvalue lambda of K and draw it on the complex plane, here the orange dot. It has two numbers. The radius r, its distance from the center, and the angle theta. Each time step, the corresponding mode is multiplied by r and rotated by theta. On the right is what that mode looks like over time. The radius is the persistence: the share of the rhythm kept each step. Right now it is 0.93, inside the circle: the rhythm keeps 93 percent each step and fades. Click. Put it exactly on the circle: persistence one, the rhythm goes on forever. Click. Push it outside: above one, it grows, an unstable rhythm. Click. The angle sets the frequency: open it and the rhythm oscillates faster. With EEG sampled 256 times a second, an angle of 0.35 is about 14 hertz. Click. A real K has many eigenvalues, and the signal is the sum of their modes. So from now on I will only talk about two numbers per eigenvalue: its frequency and its persistence. Next, where these eigenvalues come from on real EEG.', BG6))

# 5b. worked example on real EEG: 3 channels, a 3 by 3 K, 3 eigenvalues
E3 = json.load(open(os.path.join(HERE, 'chb01_3ch.json')))
g = T(0, 4, '1  Each time point is 3 numbers', 15, 600, INK2) + T(440, 4, '2  Fit one 3 × 3 matrix K', 15, 600, INK2) + T(790, 4, '3  Compute its 3 eigenvalues', 15, 600, INK2)
def row3(win, y0, label, col):
    w = E3['win'][win]; out = T(0, y0 + 8, label, 14, 600, col)
    out += arrow(396, y0 + 70, 424, y0 + 70)
    out += TI(440, y0 + 22, 'x(t+1) ≈ K · x(t)', 16, INK2)
    mx0, mx1 = 470, 680
    for bx, sgn in ((mx0, 1), (mx1, -1)):
        out += L(bx, y0 + 34, bx, y0 + 110, AXIS, 1.2) + L(bx, y0 + 34, bx + 7 * sgn, y0 + 34, AXIS, 1.2) + L(bx, y0 + 110, bx + 7 * sgn, y0 + 110, AXIS, 1.2)
    for i in range(3):
        for j in range(3):
            out += T(mx0 + 40 + j * 66, y0 + 56 + i * 24, f"{w['K'][i][j]:.2f}".replace('-', '−'), 15, 400, INK2, 'middle')
    out += T(440, y0 + 128, 'least squares over all 255 pairs of steps', 13, 400, AXIS)
    out += arrow(694, y0 + 70, 760, y0 + 70)
    def nm(n, size): return f'λ<tspan baseline-shift="sub" font-size="{round(size * 0.68, 1)}">{n}</tspan>'
    lam = [z for z in w['lam'] if abs(z[1]) < 1e-6] + [z for z in w['lam'] if z[1] > 1e-6] + [z for z in w['lam'] if z[1] < -1e-6]
    for k, (re_, im_) in enumerate(lam):
        r = math.hypot(re_, im_); f = abs(math.atan2(im_, re_)) * E3['fs'] / (2 * math.pi)
        osc = abs(im_) > 1e-6; hot = osc and win == 'seizure'
        sign = '+' if im_ >= 0 else '−'
        val = f'{re_:.2f}' if not osc else f'{re_:.2f} {sign} {abs(im_):.2f}i'
        yy = y0 + 44 + k * 32
        out += T(800, yy, f'{nm(k + 1, 17)} = {val}', 17, 600 if hot else 400, ACC_T if hot else INK2)
        out += T(985, yy, (f'{f:.1f} Hz, ' if osc else 'no rhythm, ') + f'persistence {r:.2f}', 14, 400, ACC_T if hot else AXIS)
    return out
g += '<g class="fragment fade-out" data-fragment-index="2">' + row3('before', 18, 'Before onset, 4 s of EEG', INK2) + '</g>'
g += F(2, row3('seizure', 18, 'In the seizure, 4 s of EEG', ACC_T))
slide('On real EEG: data, then K, then eigenvalues | 3 channels give a 3 × 3 matrix K, and K gives 3 eigenvalues', SVG(g), mark='The idea, worked',
      html_=demo('trace3', 0, 34, 392, 116) + demo('move3', 0, 158, 1130, 312) + steps(4),
      ref='CHB-MIT chb01 file 03, channels FP1-F7, FP2-F8, T8-P8, 1 to 25 Hz, 64 samples per second, DMD: K = X′ X⁺',
      notes=withbg('Let me make this concrete with real EEG. Take three channels and a four second window before the seizure. At every time point the three electrodes give three numbers, so the state is a vector of three numbers. Step two: find one three by three matrix K so that the next vector is approximately K times the current one, for all 255 pairs of neighboring time points. That is a least squares fit, and it is exactly what DMD does. Step three: a three by three matrix has three eigenvalues, lambda one, two and three. Click. Here they are on the unit circle. All three sit just inside, close to one. As before, the radius gives the persistence and the angle gives the frequency. Click. Let me zoom in near one. Lambda one sits on the axis: a real number, no oscillation, a slow drift. Lambda two and three are mirror images, one above and one below: together they are one rhythm, at about 0.6 hertz, with persistence 0.74, so it dies out fast. Click. Now the same recipe on four seconds inside the seizure. We use the seizure here because it is the clearest change, a good first test of the reading. The pre-ictal changes are much subtler, as the next slide shows. The numbers on top change, and on the circle two things happen. First, lambda two and three move outward: persistence goes up from 0.74 to 0.92, so the rhythm lasts about three and a half times longer before it dies out. Click. Second, they turn, the shaded wedge: the frequency goes up from 0.6 to 1.0 hertz. In the seizure, one rhythm takes over, keeps going, and speeds up a little. Lambda one barely moves.', BG5b))

# 7. live on real EEG (demos.js REG.dmd)
g = T(0, 410, 'How: take 4 s of EEG, fit the matrix K that best predicts each sample from the previous 10, plot its 10 eigenvalues.', 18, 400, INK2)
g += F(0, T(0, 446, 'At onset the strongest rhythm locks in and its persistence rises toward 1. Before onset, nothing stands out. That is the hard part.', 19, 600, ACC_T))
slide('Eigenvalues see the seizure, not the half hour before | Live on real EEG, K refit every half second on a 4 s window', SVG(g), mark='The idea, live',
      html_=demo('dmd', 0, 0, 1130, 385),
      ref='CHB-MIT chb01 file 03, channel T8 to P8, 4 s windows, delay embedded DMD of order 10, computed live in your browser from the real recording',
      notes=withbg('Our goal is the half hour before a seizure. But first a sanity check: can these eigenvalues see anything at all? So we start with the clearest change, the seizure itself. Here is the same reading, computed live in the browser from the actual recording. Top left is one EEG channel, 50 seconds before the seizure and 40 after. The orange box is a four second window that slides along. For each window we fit K, the matrix that best predicts each sample from the ten before it. That is a small version of DMD. K has ten eigenvalues, drawn on the circle, and since they come in mirror pairs, that is five rhythms. The big orange pair is the strongest rhythm, the one carrying the most power. Below the trace I track every rhythm over time: its persistence, and its frequency. Gray dots are all five, the orange line is the strongest. Watch the onset. The seizure rhythm takes over, around two to three hertz in this child, and its persistence rises toward one: a rhythm that keeps going. Click. But look before the onset. Nothing stands out. The spectrum clearly sees the seizure. Seeing it coming, the pre-ictal half hour, is the hard part, and that is why we learn the lift instead of fixing it by hand.', ['不是 10 个通道：这一页只用 1 个通道（T8-P8）。10 来自延迟嵌入：把这个通道最近 10 个采样值 x(t), x(t−1), …, x(t−9) 叠成一个 10 维状态向量，所以 K 是 10×10，有 10 个特征值。', '和第 7 页的区别：第 7 页是 3 个通道、每个时刻取当前值，状态 3 维，K 是 3×3。这一页是 1 个通道、取过去 10 个值，状态 10 维，K 是 10×10。两种都是“选观测函数”，即不同的 lift。', '10 个特征值因为 K 是实数矩阵，复数的成对出现，所以右边列出 5 种节律（每对一行）。这时 K 是伴随矩阵形式，它的特征值等于 10 阶自回归模型多项式的根，浏览器里直接求根。', 'Hz 和 λ 的关系：两条折线都来自同一个特征值 λ = r·e^(iθ)。半径 |λ| = r 看持续多久；频率由角度换算，f = θ/(2π) × 采样率（这里每秒 64 个采样，θ = 0.24 约 2.4 Hz）。所以两条线是一个点在圆上的两个坐标：离圆心多远、转了多大角度。频率最高只能到 32 Hz（采样率的一半，对应 θ = π，圆的最左边）。', '左边两条折线（他要求把原来右侧的数字表改成随时间的折线）：上面是半径 |λ|，下面是频率（对数坐标，1、3、10、30 Hz）。每 0.5 秒一个窗口，灰点是这个窗口里全部 5 种节律，橙线是能量最大的那一个。发作前橙线的频率上下乱跳，说明没有哪个节律占主导；发作后锁定在约 2 到 3 Hz，半径贴近 1。', '窗口：每次取 4 秒（256 个采样），每 0.5 秒滑动一次重新拟合。相邻窗口重叠 3.5 秒（87.5%），所以特征值和下面的半径曲线变化是平滑的，相邻两个点不是独立的估计。重叠只为了画面连续，不增加信息。细节：下面的半径曲线是每 0.5 秒算一个点；播放时上面的窗口以 6 倍速连续滑动，每一帧都重新拟合，所以圆上的点是连续移动的。', '为什么这两页（第 7、8 页）看的是发作期，不是发作前：任务确实是发作前 30 分钟。这两页是先验证“读特征值”这个方法本身有没有用，所以拿变化最明显的发作期来演示：发作一来，最强的节律锁定、persistence 升向 1，一眼就看得出。然后指出发作前什么都看不出来，说明用固定的 DMD 坐标做预测很难，这就引出下一部分：用网络学提升坐标（KSNet）。一句话：发作期是方法的“合格测试”，发作前才是真正的难题。']))

# 7b. DMD vs EDMD vs deep Koopman: the lift is the whole difference (demos.js REG.lift3)
def card(x, name, who, rows, verdict, hot=False):
    out = R(x, 0, 370, 196, KEYBG if hot else GROUP, 4)
    if hot: out += R(x, 0, 370, 5, ACC, 0)
    out += T(x + 20, 36, name, 24, 600, ACC_T if hot else INK) + T(x + 20, 60, who, 15, 400, INK2)
    for k, r_ in enumerate(rows): out += T(x + 20, 96 + k * 26, r_, 18, 400, INK)
    out += T(x + 20, 176, verdict, 17, 600, ACC_T if hot else INK2)
    return out
g = card(0, 'DMD', 'Schmid 2010', ['Coordinates: the raw measurements,', 'such as EEG voltages'], 'One fit, but only as linear as the raw data')
g += card(395, 'EDMD', 'Williams, Kevrekidis, Rowley 2015', ['Coordinates: functions you choose,', 'such as x, x², sin x'], 'Exact if you guess right, large if not')
g += card(790, 'Deep Koopman', 'Lusch, Kutz, Brunton 2018', ['Coordinates: learned by a neural', 'network, trained together with K'], 'Finds them from data. KSNet is one', hot=True)
slide('DMD, EDMD, deep Koopman: same K, new coordinates | All three fit a linear K. They differ in the coordinates it acts on', SVG(g), mark='The idea',
      html_=demo('lift3', 0, 216, 1130, 254) + steps(3),
      ref='Schmid, J. Fluid Mech. 2010 | Williams et al., J. Nonlinear Sci. 2015 | Lusch et al., Nat. Commun. 2018 | toy after Brunton et al., PLoS ONE 2016',
      notes=withbg('Before our method, one distinction matters more than anything else. All Koopman methods fit a linear matrix K. What differs is the coordinates K acts on. DMD uses the raw measurements, here the EEG voltages. That is what we did on the last two slides. EDMD lets you choose a dictionary of functions, such as squares or sines. Deep Koopman learns the coordinates with a neural network. Here is why that matters, on a toy system. x shrinks by ten percent each step, and y chases x squared. The plot shows y step by step. The dots are the true y: x squared kicks it up, then it slowly comes back down. Click. DMD fits the best two by two K on x and y. It misses the rise completely: it can only take weighted sums of x and y, and no weighted sum of x and y gives x squared. Click. Now add x squared as a third coordinate. x squared also just shrinks, by a factor 0.81, so in x, y and x squared everything is linear, and a three by three K is exact. The orange line lies on the dots. Click. The catch: here we knew the formula, so we knew to add x squared. EEG comes with no formula. So we let a network learn the coordinates. That is deep Koopman, and KSNet is one.',
      ['一句话：三种方法都拟合一个线性矩阵 K，区别只在 K 作用在什么坐标（观测函数）上。DMD：坐标就是原始测量值（脑电电压），K = X′X⁺，一次最小二乘，第 7、8 页就是 DMD。EDMD（extended DMD）：人工挑一组函数（字典），比如 x、x²、sin x，在这些函数上拟合 K。字典挑对了可以精确，挑不对就要放很多函数，K 变得很大，仍然不准。Deep Koopman：用神经网络（编码器）学出坐标，和 K 一起训练，再用解码器保证能变回原来的数据。KSNet 属于这一类。',
       '最白话的区别（被问没懂时这样讲）：K 永远是线性的，意思是“下一步的每个数 = 现在这些数的加权和”，只能加、只能乘常数。真实规则是 y 下一步 = 0.5·y + 0.5·x²。DMD 只盯着 x 和 y 两个数，不管权重怎么配，x 和 y 的加权和都凑不出 x²，所以拟合失败。EDMD 多盯一个数 x²，规则就变成 y 下一步 = 0.5·y + 0.5·(x²)，正好是加权和；而 x² 自己下一步 = 0.81·x²，也是加权和，于是全部线性，K 精确。所以三种方法的区别只是“谁来决定盯哪些数”：DMD 谁也不决定，直接用原始测量；EDMD 由人来挑；Deep Koopman 由网络来学。类比：正方形边长每天变长，面积不是边长的线性函数，但如果把“面积”本身也记下来，规则就简单了。脑电不知道该记哪个“x²”，所以让网络去找。',
       '下面那张图怎么读（已改成按步数画）：横轴是步数，纵轴是 y，黑点是真实的 y。从 −0.3 出发，第 1 步就被 0.5·x² 推到 0.98（x = 1.5 时 x² = 2.25），第 3 步左右到峰值约 1.44，之后 x 越来越小，y 慢慢回落。深灰线标着 “DMD: uses only x and y”：最好的 2×2 K ≈ [[0.90, 0], [−0.01, 0.77]]，几乎不让 x 影响 y，所以 y 从 −0.3 慢慢衰减到 0，完全没有那个上冲。橙线标着 “EDMD: also uses x²”：多了 x² 这个坐标，K 精确，每一步都压在黑点上。数字：步 0 到 4 真实 y = −0.30、0.98、1.40、1.44、1.32；DMD = −0.30、−0.25、−0.20、−0.17、−0.14。',
       '玩具例子（出自 Brunton、Brunton、Proctor、Kutz 2016 PLoS ONE 的经典例子，这里改成离散时间）：x(t+1) = 0.9·x(t)，y(t+1) = 0.5·y(t) + 0.5·x(t)²。y 里有 x²，所以在 (x, y) 坐标里是非线性的。轨迹从 (1.5, −0.3) 出发，y 先升到约 1.4，再沿着曲线 y ≈ 1.61·x² 回到原点。',
       'DMD 那条线：用 6 条训练轨迹在 (x, y) 上拟合最佳 2×2 的 K（浏览器里现算），K ≈ [[0.90, 0], [−0.01, 0.77]]，从同一起点往前推，y 几乎一直贴着 0，完全没有那个上升。原因是线性的 K 表示不了 x² 的作用。',
       'EDMD 那条线：坐标加上 x²，变成 (x, y, x²)。因为 x²(t+1) = 0.81·x(t)²，三个坐标往前一步都是线性组合：K = [[0.9, 0, 0], [0, 0.5, 0.5], [0, 0, 0.81]]，精确。所以橙线和真实点完全重合。这就是 Koopman 的意思：换对了坐标，非线性系统就变成线性。',
       '为什么 EEG 要用 Deep Koopman：玩具例子我们知道公式，所以知道该加 x²。脑电没有公式，不知道该加什么函数，手工字典要么猜不中，要么要放成千上万个。Deep Koopman 让网络从数据里学出这组坐标，并用多步预测检查它在新坐标里是否真的近似线性。',
       '这一页对应他的总结：在原始电压里脑电不是线性的，或者很难线性；去寻找一个隐空间，让它在里面近似线性。我们的 KSNet 就是这种 Deep Koopman Network（Lusch、Kutz、Brunton 2018 Nature Communications 的思路），再加上满矩阵 K、按频率的模式选择和分类器。',
       '可能被问：深度 Koopman 的坐标是有限维的，只能近似线性，不保证精确，所以要用多步预测损失约束。另外学出来的坐标不一定好解释，这是代价。']))

# 8. KSNet overview on the paper figure
sc = 760 / 2514
fx, fy = 0, 6
g = IMG(fx, fy, 760, round(1050 * sc), 'figs/paper/flow_chart.png', 0, frame=False, fit='meet')
def badge(x, y, k): return C(fx + x * sc, fy + y * sc, 16, ACC) + T(fx + x * sc, fy + y * sc + 6, str(k), 18, 700, '#fff', 'middle')
call = [(450, 470, 'Encoder φ: the learned coordinates', '0.125 s of one channel becomes 16 numbers'),
        (1080, 600, 'One 16 × 16 K steps them ahead', 'decoder ψ checks 3 steps against real EEG'),
        (95, 830, 'Keep rhythms by frequency', 'a learned soft band over the eigenvalues of K'),
        (2317, 973, 'A small conv net classifies', 'pre-ictal or inter-ictal')]
REG4 = [(0, 6, 195, 201), (195, 6, 565, 201), (0, 207, 280, 116), (280, 207, 480, 116)]
def dim(k): return ''.join(R(x, y, w, h, BG, 0, 'opacity="0.78"') for j, (x, y, w, h) in enumerate(REG4) if j != k)
g_mask = f'<g class="fragment fade-out" data-fragment-index="1">{dim(0)}</g>' + ''.join(f'<g class="fragment current-visible" data-fragment-index="{k}">{dim(k)}</g>' for k in (1, 2)) + F(3, dim(3))
for k, (x, y, a, b) in enumerate(call):
    inner = badge(x, y, k + 1) + C(796, 36 + k * 82, 14, ACC) + T(796, 42 + k * 82, str(k + 1), 16, 700, '#fff', 'middle')
    inner += T(820, 42 + k * 82, a, 19, 600, INK) + T(820, 66 + k * 82, b, 17, 400, INK2)
    g += inner if k == 0 else F(k, inner)
g += g_mask
g += T(0, 352, 'In plain words: 10 s of EEG in, probability of “within 30 minutes of a seizure” out.', 19, 400, INK)
g += IMG(0, 380, 60, 60, 'figs/people/steven-brunton.jpg', 4) + IMG(68, 380, 60, 60, 'figs/people/nathan-kutz.jpg', 4)
g += T(144, 404, 'Builds on deep Koopman networks', 17, 600, INK) + T(144, 428, 'Lusch, Kutz, Brunton, Nat. Commun. 2018', 15, 400, INK2)
g += F(3, keybox(600, 386, 520, f'Loss = reconstruction + {kw("3 step prediction")} + class', 19))
slide('KSNet learns the lift and K from EEG | then keeps the useful rhythms and classifies', SVG(g), mark='Our method', status='pub',
      ref='Chen, Sun, Chen, Lu, KSNet, IEEE BIBM 2026, Fig. 2 | Lusch, Kutz, Brunton, Nat. Commun. 2018',
      notes=withbg('This is KSNet, the figure from our paper. In plain words: ten seconds of EEG go in, and out comes the probability that this segment lies in the thirty minutes before a seizure. It is a deep Koopman network, as on the last slide. I will walk through the figure one part at a time. Four parts. One: within the segment we slide a short window of an eighth of a second, and the encoder phi maps each channel’s snapshot to sixteen numbers, coordinates in which the EEG should step forward linearly. Click. Two: one sixteen by sixteen matrix K, shared by all channels, moves the latent state forward in time. It is a full matrix, not a diagonal one, so modes can couple and rotate. During training K must predict three steps ahead, and the decoder psi turns each prediction back into EEG and checks it against what really happened. Click. Three: every eigenvalue of K has a frequency, as we just saw. A soft band with learned edges decides which modes to keep. Click. Four: a small convolutional network reads the kept modes and classifies. Everything is trained together, with one loss: reconstruct the input, predict three steps ahead, and classify. Siji Chen and Yanshen Sun built it, on the deep Koopman networks of Lusch, Kutz and Brunton.', ['一句话：输入 10 秒、23 个通道的脑电，输出“这段处在发作前 30 分钟内”的概率。四个部件一起训练。', '① 编码器 φ：在 10 秒片段内用长度 d 的短窗口逐点滑动（步长 1 个采样，共 L = S − d + 1 个快照）。每个快照经 φ 映射成潜空间状态 z，每个通道各得一个 k 维向量（k = 16），即 z 是 C×k。这一步就是“学出来的 lift”，取代第 7 页的“直接用 3 个电压”和第 8 页的“用过去 10 个值”。', '② K 和解码器 ψ：一个 16×16 的实数满矩阵 K，所有通道共用，让 z(τ+1) ≈ z(τ)·K。用满矩阵而不是对角矩阵，模式之间可以耦合、可以旋转（才能有复数特征值、有频率）。训练时让 K 连乘往前推 1 到 H 步（H = 3），ψ 把预测解码回脑电，和真实的下几步比较。这保证潜空间真的近似线性。', '③ 模式选择：对 K 求 16 个特征值，每个换成连续时间 μ = log λ / Δt，得到频率 f = |Im μ| / 2π 和衰减率 Re μ（论文用衰减率；台上我们说持续度，就是 |λ|，衰减率越低持续度越高）。再学一个频带 [f_low, f_high]，每个模式的权重 = sigmoid(c(f − f_low)) × sigmoid(c(f_high − f))，频带内接近 1、频带外接近 0，边缘是软的、可微的，所以频带边界也能被梯度学出来。然后把加权后的模式变换作用到 z 上，得到加权后的潜表示。共轭的一对模式权重相同。', '要说清楚的一点：这里的频率是潜空间模式的频率，不等于脑电信号本身的频率，因为编码器是非线性的。论文原文：“This frequency describes the oscillation of a learned latent mode and is distinct from the signal frequency of the EEG.”', '④ 分类器：把所有快照的加权潜表示排成张量 Z（L×k×C），用一个小卷积网络（借鉴 EEGNet 一类结构）：沿时间卷积，再在通道和模式上做空间滤波，池化、全连接，输出概率。', '损失：L = λ1·重建 + λ2·多步预测 + 分类。重建保证潜状态保留输入信息，多步预测保证线性动力学，分类负责任务。', '模式选择有用吗：论文消融里，加上模式选择后 F1 从 0.69 到 0.81（CHB-MIT）、0.72 到 0.82（SIENA）。后面结果页会讲。', '和第 8 页最大的不同：第 8 页每个 4 秒窗口单独拟合一个 K；KSNet 只有一个 K，用全部训练数据一起学出来，所有片段、所有通道共用。所以 KSNet 的特征值是模型的固定属性，不随时间窗口变化；随片段变化的是潜状态 z，以及它在各个模式上的投影。', 'KSNet 里的时间尺度（对照第 7、8 页）：两个数据集都是每秒 256 个采样（SIENA 从 512 降到 256）。一个样本 = 10 秒片段 = 2560 个采样点 × 23 个通道（SIENA 17 个）。片段内用 d = 32 个采样点（0.125 秒）的窗口逐点滑动，步长 1 个采样，得到 2560 − 32 + 1 = 2529 个快照。每个快照是 23 个通道 × 32 个点，编码器把每个通道的 32 个点压成 16 个数，所以 16 是“一个通道 0.125 秒”的潜空间表示，不是时间长度。K 每乘一次往前走 1 个采样（1/256 秒，约 3.9 毫秒），所以模式频率最高 128 Hz，论文图 3 的频率轴正是 0 到 128 Hz。', '怎么读这张图（他说没看懂）：上半部分是“学坐标、学 K”，下半部分是“用 K 分类”。上半部分从左到右：最左是 10 秒、23 通道的脑电，蓝框是一个 0.125 秒的快照 X_τ。φ 是编码器，把快照变成潜状态 z_τ（深蓝竖条）。往右三行：第一行 z 乘一次 K 得到 z_τ+1（红块），第二行乘两次得到 z_τ+2（黄块），最后一行乘 h 次得到 z_τ+h（绿块）。ψ 是解码器，把这些预测变回脑电 X̂，最右边和真实的后几步脑电对比。虚线表示这一路的损失（重建和预测）。下半部分：左边彩色方格就是学到的 16×16 矩阵 K，旁边小图是它的特征值（按频率排开），Mode Selection 按频率给每个模式一个权重，得到加权后的潜表示（条纹方块），再经过时间卷积、模式维卷积、通道维卷积、平均池化，输出发作前的概率。实线表示分类损失。图中编码器下面写的 Dimension Expansion 是论文图的原标签，指“提升到新坐标”这个概念。按论文的设定，每个通道 32 个点变成 16 个数，数量上其实是变少的，被问时这样解释。', '为什么先过编码器，而不是直接对原始脑电做 Koopman（他问过）：2560 是时间长度，不是维度。Koopman 沿着时间一步一步走，点多反而好，配对多、K 拟合得稳。真正的问题有两个。第一，原始电压不是好的观测函数：直接用电压就是 DMD，脑电是非线性的，线性 K 拟合得很粗（第 7 页 3 通道的例子频率就不准）。Koopman 的关键是换坐标，让动力学在新坐标里变成线性，编码器就是学这组坐标。这是主要原因。第二，维度和参数：如果直接把 23 个通道 × 32 个点的快照当状态，状态有 736 维，K 是 736×736，约 54 万个参数，数据不够，容易过拟合，特征值也没法读。KSNet 每个通道单独编码成 16 维，所有通道共用一个 16×16 的 K（256 个参数），相当于把 23 个通道当成同一种动力学的 23 条轨迹。编码器 32 到 16 确实有压缩，但目的不是压缩本身，而是找到能用一个小 K 描述的坐标。', '16 怎么来的：k = 16 是潜空间维度，是人为设定的超参数，不是从数据算出来的。论文实现细节一节写的是：编码器和解码器都是 2 层、隐藏维度 64，并设 d = 32、k = 16、λ1 = λ2 = 1（原文 “we set d = 32, k = 16, and λ1 = λ2 = 1”）。论文没有报告 k 的调参过程或敏感性分析。k 决定 K 是 k×k，所以有 16 个特征值；复数成对，最多约 8 种节律。被问“为什么是 16”：诚实回答是常用的取值、在验证集上效果可以，没有系统扫过；改 k 的影响是未来工作。讲之前最好跟 Siji 确认当时是否试过别的 k。', '多步预测到底怎么做、做了几步（论文第 III 节、式 (2)(3)(8)、表 I）：H = 3。对每个快照 X_τ，先编码成 z = φ(X_τ)，然后同时做三件事：乘一次 K 预测 1 步后，乘两次 K² 预测 2 步后，乘三次 K³ 预测 3 步后；每个都用解码器 ψ 变回脑电，和真实的 X_τ+1、X_τ+2、X_τ+3 比较。损失 L_pred = 1/(L−H) · Σ_τ Σ_{h=1..3} ‖ψ(φ(X_τ)K^h) − X_τ+h‖²，三步的误差等权相加，没有加权，所有起点 τ 取平均。总损失 = λ1·L_recon + λ2·L_pred + L_cls，λ1 = λ2 = 1。一步是 1 个采样（1/256 秒，约 3.9 毫秒），所以 3 步只往前看约 12 毫秒。论文只比较了两种：KSNet* 只用 1 步（H = 1），KSNet 用 1 到 3 步（H = 3）。H = 3 比 H = 1 每个指标最多提高 0.02（CHB-MIT F1 0.79 到 0.81，SIENA F1 0.80 到 0.82）。没有试过 H = 2、5、10 等其他值，被问时如实说，属于未来工作。可能被追问的一点：快照窗口 32 个点、步长 1 个点，所以 X_τ+1 和 X_τ 有 31 个点重合，预测里真正新的只有 1 到 3 个点；这让任务偏容易，但多步约束仍然逼 K 的连乘保持一致。',
       '和 Lusch 2018 的关系：同样是自编码器加线性 K 的“深度 Koopman”结构；KSNet 的新东西是满矩阵 K 加按频率的软模式选择，以及接一个分类器做发作预测。']))
