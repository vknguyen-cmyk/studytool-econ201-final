# Topics: (id, part, title, slide ranges "MMDD:a-b", key definitions [(term, text, slide "MMDD_pp")])
# part: "pre" = before the midterm, "post" = micro after the midterm, "macro"
T = [
 ("T1","pre","Markets, supply and demand, equilibrium",["0902:3-23","0904:3-9"],[
   ("Market","A market is defined by a specific product being bought and sold, a particular location, and a time.","0902_04"),
   ("Demand curve","Demand curves show the relation between the price and the quantity demanded by consumers in a market, holding all other factors that influence demand constant.","0902_08"),
   ("Inverse demand and choke point","Solving for P gives the inverse demand curve. The price at which quantity demanded equals zero (y-intercept) is the demand choke point.","0902_11"),
   ("Change in quantity demanded vs change in demand","A change in quantity demanded is a movement along the demand curve caused by a change in the good's own price. A change in demand is a shift of the whole curve, caused by any other factor.","0902_12"),
   ("Equilibrium","In equilibrium, quantity demanded equals quantity supplied: Q^D = Q^S. Solve for Pe, then plug Pe into either curve to get Qe.","0902_23"),
   ("Excess demand / supply","At any price different from the equilibrium price there is excess demand (price too low) or excess supply (price too high).","0904_07")]),
 ("T2","pre","Elasticity",["0904:10-21","0911:3-9"],[
   ("Price elasticity","Percentage change in quantity demanded (or supplied) resulting from a 1% change in price: E = %ΔQ / %ΔP = (ΔQ/ΔP)·(P/Q).","0904_14"),
   ("Elastic / unit / inelastic","Elastic: |E_D| > 1. Unit elastic: |E_D| = 1. Inelastic: |E_D| < 1. Along a linear demand curve elasticity varies even though the slope is constant; the midpoint is unit elastic.","0904_18"),
   ("Perfectly inelastic / elastic","Perfectly inelastic: vertical curve, elasticity = 0. Perfectly elastic: horizontal curve, elasticity = ∞.","0911_05"),
   ("What makes demand more elastic","Elasticities are larger in the long run, and demand is more inelastic as the product definition broadens (bagels vs food).","0911_03"),
   ("Income elasticity","E_I = %ΔQ / %ΔI. Inferior: E_I < 0. Normal: E_I > 0 (necessity 0 < E_I < 1, luxury E_I > 1).","0911_07"),
   ("Cross-price elasticity","E_XY = %ΔQ_X / %ΔP_Y. Substitutes: E_XY > 0. Complements: E_XY < 0.","0911_08")]),
 ("T3","pre","Consumer and producer surplus",["0911:10-13","0914:3-19"],[
   ("Consumer surplus","The difference between the maximum amount consumers are willing to pay and the price they have to pay for a good: the area below demand and above the price.","0914_07"),
   ("Producer surplus","The difference between the minimum amount producers must receive to supply a good and the amount they are paid: the area above supply and below the price.","0914_09"),
   ("Shifts and surplus","When demand shifts right with supply fixed, the equilibrium moves along the supply curve; recompute both triangles at the new equilibrium.","0914_17")]),
 ("T4","pre","Price ceilings and floors",["0914:20-34"],[
   ("Price ceiling / floor","A price ceiling keeps the price from going above a level (rent control). A price floor keeps it from going below a level (minimum wage).","0914_20"),
   ("Deadweight loss","The equilibrium quantity maximizes CS + PS. When a different quantity is traded, society loses potential value: the deadweight loss.","0914_20"),
   ("Ceiling findings","A binding ceiling transfers surplus from producers to consumers, creates a DWL and an excess demand.","0914_33"),
   ("DWL and elasticity","The more inelastic supply and demand are, the smaller the deadweight loss and the excess demand.","0914_34")]),
 ("T5","pre","Taxes, tax incidence and subsidies",["0916:3-19","0918:3-9"],[
   ("Per-unit tax wedge","A tax t creates a wedge between the price buyers pay and the price sellers receive: P_b = P_s + t. Who collects the tax does not matter.","0916_12"),
   ("Tax revenue","TR = t · Q₂ (tax times the quantity traded after the tax).","0916_06"),
   ("Tax shares","Consumers' share = E_S / (E_S + |E_D|). Producers' share = |E_D| / (E_S + |E_D|). The less elastic side bears more of the tax.","0916_17"),
   ("DWL of a tax","DWL = ½ (Q₁ − Q₂) · t. As a rule of thumb DWL is proportional to t², so broad bases with low rates are better.","0918_03"),
   ("Subsidy","A payment by the government to the seller (or buyer): a negative tax. P_s = P_b + s, quantity rises above equilibrium, cost = s · Q₂, and it creates a DWL.","0918_07")]),
 ("T6","pre","Preferences, utility and indifference curves",["0918:10-18","0921:3-18"],[
   ("Preference assumptions","Completeness, monotonicity (more is better), transitivity, convexity (prefer balanced bundles).","0918_12"),
   ("Utility is ordinal","Utility only ranks bundles (ordinal), it cannot measure distances between them (cardinal) or compare across people.","0918_15"),
   ("Marginal utility","The change in utility from consuming one more unit of a good, everything else constant. We usually assume diminishing marginal utility.","0918_16"),
   ("Indifference curve","All bundles that give the consumer the same level of utility.","0918_17"),
   ("IC properties","Monotonicity → downward sloping and higher curves are better. Transitivity → curves never cross. Convexity → convex to the origin.","0921_07"),
   ("MRS","MRS_XY = −ΔY/ΔX = MU_X / MU_Y: the slope of the indifference curve, the units of Y the consumer gives up for one more X.","0921_13"),
   ("Perfect substitutes / complements","Perfect substitutes: straight-line ICs. Perfect complements: L-shaped ICs (left and right shoes).","0921_15")]),
 ("T7","pre","Budget constraint and optimal choice",["0921:19-19","0923:3-21"],[
   ("Budget constraint","P_X·Q_X + P_Y·Q_Y ≤ I. As a line: Q_Y = I/P_Y − (P_X/P_Y)·Q_X. Income changes shift it parallel; price changes rotate it.","0923_05"),
   ("Optimal choice (tangency)","At an interior optimum the IC is tangent to the budget line: MRS_XY = MU_X/MU_Y = P_X/P_Y.","0923_17"),
   ("Equal marginal utility per dollar","Rearranged: MU_X/P_X = MU_Y/P_Y at the optimal bundle.","0923_17"),
   ("Different consumers","Everyone facing the same prices has the same MRS at their optimum, even with very different preferences.","0923_18")]),
 ("T8","pre","Income and substitution effects, demand curves",["0923:22-24","0925:3-24","0928:3-10"],[
   ("Income expansion path / Engel curve","The income expansion path shows optimal choices at different incomes. The Engel curve plots quantity against income (upward for normal, downward for inferior).","0925_08"),
   ("Substitution effect","As a good gets cheaper relative to the other good, the consumer buys more of it. Its direction is always opposite to the price change.","0925_14"),
   ("Income effect","A price fall raises purchasing power; the change in quantity depends on whether the good is normal or inferior.","0925_14"),
   ("Decomposition","Total effect = substitution effect + income effect. Draw a line parallel to the new budget line tangent to the old IC: A → A′ is the substitution effect, A′ → B the income effect.","0925_17"),
   ("Giffen good","An inferior good whose income effect is larger than its substitution effect, so a price decrease lowers quantity demanded.","0928_03"),
   ("Market demand","Sum individual demands horizontally (only over prices where each consumer is active).","0928_10")]),
 ("T9","pre","Production in the short and long run",["0928:11-22","0930:3-11"],[
   ("Production function","Q = f(K, L). Cobb-Douglas Q = K^α L^β, perfect substitutes Q = aK + bL, perfect complements Q = min{aK, bL}.","0928_12"),
   ("Short run vs long run","In the short run capital is fixed and only labor can be chosen; in the long run both can vary.","0928_18"),
   ("Marginal product of labor","MP_L = ΔQ/ΔL: the slope of the short-run production function; diminishing marginal returns mean MP_L falls as L rises.","0928_22"),
   ("Average product of labor","AP_L = Q/L. AP_L falls when MP_L < AP_L.","0930_08")]),
 ("T10","pre","Cost minimization, returns to scale, productivity",["0930:12-19","1002:3-21"],[
   ("Isocost line","C = R·K + W·L, so K = C/R − (W/R)·L: combinations of L and K that cost the same.","0930_14"),
   ("Isoquant","Combinations of L and K that produce the same output Q.","0930_16"),
   ("MRTS","MRTS_LK = −ΔK/ΔL = MP_L / MP_K: the slope of the isoquant.","0930_18"),
   ("Cost-minimizing rule","At an interior optimum MRTS_LK = W/R, i.e. MP_L/W = MP_K/R: equal marginal product per dollar on every input.","1002_08"),
   ("Returns to scale","If all inputs rise by the same proportion: output rises by the same proportion (CRTS), more (IRTS) or less (DRTS). Cobb-Douglas exponents summing to 1 → CRTS.","1002_11"),
   ("Total factor productivity","Q = A·F(K, L): A is TFP, how much output a firm gets from given inputs.","1002_16")]),
 ("T11","pre","Costs",["1002:22-23","1005:3-22"],[
   ("Opportunity cost","The value of what a producer gives up by using an input: the value of the next best option. Economic cost = accounting cost + opportunity cost.","1005_04"),
   ("Economic profit","Economic profit = total revenue − economic cost.","1005_05"),
   ("Fixed vs sunk costs","Fixed costs do not vary with output (rent). Sunk costs have already been incurred and cannot be recovered; they should not affect decisions.","1005_06"),
   ("Cost definitions","TC = FC + VC. AFC = FC/Q, AVC = VC/Q, ATC = TC/Q, MC = ΔTC/ΔQ = ΔVC/ΔQ.","1005_12"),
   ("MC and averages","When ATC and AVC are U-shaped, MC crosses both at their minimum points.","1005_14"),
   ("Expansion path; SR vs LR ATC","The expansion path shows optimal K and L as output grows. Long-run ATC envelopes short-run ATC curves, touching each at one point.","1005_22")]),
 ("T12","pre","Perfect competition: profit maximization and shutdown",["1007:3-17","1009:3-14"],[
   ("Assumptions","Many small firms, identical products, free entry and exit → firms are price takers.","1007_05"),
   ("Profit maximization","Produce where MR = MC; in perfect competition MR = P, so P = MC.","1007_12"),
   ("Measuring profit","π = Q·(P − ATC).","1007_15"),
   ("Short-run shutdown","If P < AVC the firm produces Q = 0; if AVC < P < ATC it keeps producing at a loss because revenue covers variable costs and part of fixed costs.","1009_06"),
   ("Short-run supply curve","The MC curve above the minimum of AVC.","1009_12"),
   ("Producer surplus of a firm","PS = TR − VC = Q·(P − AVC); profit π = PS − FC.","1009_14")]),
 ("T13","pre","Market supply and long-run competitive equilibrium",["1009:15-30","1012:3-19"],[
   ("Market supply","Sum the firms' supply curves horizontally.","1009_15"),
   ("Long-run equilibrium","Entry and exit drive economic profit to zero: P = LMC = min LATC.","1009_30"),
   ("Long-run supply curve","Constant-cost industry: horizontal S_LR. Increasing costs: upward sloping. Decreasing costs: downward sloping.","1012_14"),
   ("Economic rent","Extra returns to scarce, specialized inputs; low-cost firms can earn rents while economic profit is zero.","1012_17")]),
 ("T14","post","Monopoly: market power and MR = MC",["1012:20-21","1016:2-20"],[
   ("Monopoly and market power","Market power is the ability of a firm to influence the price it sells at; a monopoly is a single seller of a good with no close substitutes.","1016_02"),
   ("Barriers to entry","Natural monopoly (decreasing ATC, large FC), switching costs and network effects, product differentiation, control of key inputs, government regulation (licenses, patents).","1016_03"),
   ("Monopolist's MR","MR = P + (ΔP/ΔQ)·Q < P, because to sell one more unit the price falls on all units. Linear demand P = a − bQ gives MR = a − 2bQ.","1016_11"),
   ("Profit max","Choose Q where MR = MC, then read the price off the demand curve.","1016_14"),
   ("Revenue and elasticity","Total revenue is maximized where MR = 0, which is the unit-elastic point; MR > 0 on the elastic part of demand.","1016_12")]),
 ("T15","post","Monopoly welfare, Lerner index, regulation and cartels",["1026:3-19"],[
   ("No supply curve","Monopolists have a supply rule (MR = MC) but no supply curve.","1026_05"),
   ("Lerner index","(P − MC)/P = −1/E_D: the more elastic demand is, the smaller the markup.","1026_07"),
   ("Welfare","Monopoly lowers CS, raises PS and creates a deadweight loss compared with perfect competition.","1026_10"),
   ("Cartel","An agreement among competing firms to coordinate their behavior to raise profits; illegal in the U.S. since 1890.","1026_13")]),
 ("T16","post","Price discrimination",["1026:20-26","1028:2-8"],[
   ("First-degree","Charge each consumer her willingness to pay: all CS becomes PS, MR = P, quantity equals the competitive quantity, so there is no deadweight loss.","1026_25"),
   ("Third-degree","Charge different prices to identifiable groups (students, seniors); higher prices to groups with less elastic demand.","1026_26"),
   ("Second-degree","The firm cannot identify types, so it offers a menu (phone plans) and consumers self-select.","1026_26")]),
 ("T17","post","Monopolistic competition and oligopoly",["1028:9-14"],[
   ("Monopolistic competition","Many firms sell differentiated products with free entry; each faces a downward-sloping demand and sets MR = MC.","1028_10"),
   ("Long run","Entry shifts each firm's demand left until P = ATC (zero profit), but P > MC and firms do not produce at min ATC.","1028_13"),
   ("Oligopoly","A few firms whose strategic interaction matters, so we use game theory.","1028_14")]),
 ("T18","post","Game theory: static games and Nash equilibrium",["1028:15-19","1030:2-11"],[
   ("Static game","Players choose simultaneously; described by players, strategies and payoffs (normal form).","1028_16"),
   ("Nash equilibrium","Every player chooses the best strategy given what the others choose, so nobody wants to change after seeing the others' choices.","1028_18"),
   ("Dominant / dominated strategy","A dominant strategy is always better than the alternatives whatever the others do; a dominated strategy is always worse.","1030_05"),
   ("Mixed strategies","Randomizing between strategies; in equilibrium each player makes the other indifferent (matching pennies: ½, ½).","1030_09")]),
 ("T19","post","Dynamic games, Cournot and Bertrand",["1030:12-16","1102:2-19"],[
   ("Repeated games","Threats of future punishment can sustain cooperation (e.g. cartels) if players value the future enough.","1030_14"),
   ("Sequential games","Drawn in extensive form and solved by backward induction; the result is the subgame-perfect equilibrium (SPE).","1102_08"),
   ("Cournot","Firms choose quantities simultaneously; each firm's MR is a − 2bq_i − bq_j. Best-response functions intersect at the Nash equilibrium.","1102_14"),
   ("Bertrand","Firms choose prices for a homogeneous good; the only NE is P₁ = P₂ = MC (Bertrand paradox).","1102_19")]),
 ("T20","post","Labor markets: labor demand and labor supply",["1104:2-15"],[
   ("Marginal revenue product","MRP_L = MP_L · MR: the extra revenue from one more unit of labor. A firm hires until MRP_L = W.","1104_05"),
   ("Labor supply","A worker splits 24 hours between leisure and work: income = h · w.","1104_10"),
   ("Wage increase","Substitution effect: leisure is more expensive, so work more. Income effect (leisure normal): work less.","1104_12"),
   ("Backward-bending supply","When the income effect dominates at high wages, labor supply bends backward.","1104_13")]),
 ("T21","post","Monopsony",["1106:2-12"],[
   ("Monopsony","A firm with market power in an input market faces an upward-sloping labor supply curve.","1106_04"),
   ("Marginal expenditure","ME: the additional amount paid to hire one more worker. It exceeds the wage because the higher wage goes to all workers.","1106_06"),
   ("Optimal hiring","Hire where MRP_L = ME; wage read from the supply curve. Employment and wages are lower than competitive, and there is a DWL.","1106_07")]),
 ("T22","post","Capital markets: present value, NPV and risk",["1106:13-30","1109:2-11"],[
   ("Future value","V_t = A(1 + r)^t.","1106_17"),
   ("Present discounted value","PDV = V_t / (1 + r)^t; PDV falls as the interest rate rises.","1106_22"),
   ("Net present value","NPV = −cost today + PDV of future returns; invest if NPV > 0. A perpetuity of X per year is worth X/r.","1106_24"),
   ("Expected value","Weights each payoff by its probability: E[NPV].","1106_27"),
   ("Risk aversion","People maximize expected utility; a risk-averse investor prefers a certain payoff to a gamble with the same expected value.","1106_30")]),
 ("T23","post","Externalities and Pigouvian taxes",["1109:12-20","1111:2-10"],[
   ("Externality","A cost or benefit that affects a third party not directly involved in a transaction.","1109_13"),
   ("Negative externality","Firms ignore the external marginal cost (EMC), so the market produces too much. SMC = MC + EMC; social optimum where SMC = demand.","1109_19"),
   ("Positive externality","An external marginal benefit (EMB) is ignored, so the market produces too little. SMB = MB + EMB.","1111_07"),
   ("Fixes","Command and control; private negotiation (Coase theorem: with low transaction costs bargaining is efficient); Pigouvian tax = EMC (or subsidy = EMB).","1111_09")]),
 ("T24","post","Public goods",["1111:11-17"],[
   ("Public good","Non-rival and non-excludable.","1111_11"),
   ("Total marginal benefit","Sum individual marginal benefits vertically: MB_T = Σ MB_i. Optimal quantity where MB_T = MC.","1111_12"),
   ("Under-provision and free riding","Individuals ignore the benefit to others and may free-ride, so private provision is too small; the government provides it, funded by taxes.","1111_14")]),
 ("T25","post","General equilibrium: linked markets",["1111:18-26","1113:2-13"],[
   ("Partial vs general equilibrium","Partial equilibrium looks at one market in isolation; general equilibrium studies several markets at once, including their effects on each other.","1113_03"),
   ("Solving linked markets","Equate supply and demand in each market, get each price as a function of the other, then solve the 2×2 system.","1113_08")]),
 ("T26","post","Efficiency, social welfare and the welfare theorems",["1113:14-26","1116:2-14"],[
   ("Social welfare function","W = F(U₁, …, U_N). Utilitarian: W = U₁ + … + U_N. Rawlsian: W = min{U₁, …, U_N}.","1113_15"),
   ("Pareto efficiency","No way to make at least one person better off without making anyone worse off; independent of equity.","1113_16"),
   ("Exchange efficiency","Indifference curves tangent: MRS_Jeff = MRS_Kim. Those points form the contract curve.","1113_25"),
   ("Input efficiency","MRTS equal across firms (= W/R in competitive markets): the production contract curve.","1116_09"),
   ("PPF and MRT","The PPF shows efficient output combinations; its slope is the MRT = MC_wine / MC_asp, the units of one good given up for one more of the other.","1116_11"),
   ("Output efficiency","MRS = MRT: the economy produces the mix consumers want; competition gives MRS = P_wine/P_asp = MRT.","1116_13"),
   ("Welfare theorems","First: perfectly competitive markets are Pareto efficient (no market power, externalities, public goods or asymmetric information). Second: any Pareto-efficient allocation can be a competitive equilibrium after redistribution.","1116_14")]),
 ("T27","post","International trade",["1116:15-18","1118:2-22"],[
   ("Absolute advantage","A country can produce more of a good with the same inputs.","1118_07"),
   ("Comparative advantage","A country's opportunity cost of producing the good is lower than another country's; possible even without absolute advantage in anything.","1118_08"),
   ("Terms of trade","Must lie between the two countries' opportunity costs for both to gain; trade lets countries consume beyond their PPF (the CPF).","1118_11"),
   ("Welfare of trade","Imports: consumers gain, domestic producers lose. Exports: reversed. Gains outweigh losses.","1118_16"),
   ("Tariff","A unit tax on imports: P_domestic = P_world + tariff. Producers gain, the government collects revenue, and two DWL triangles appear.","1118_20")]),
 ("T28","macro","GDP: nominal, real and the deflator",["1118:23-23","1120:3-15"],[
   ("Micro vs macro","Macroeconomics studies economy-wide phenomena: inflation, unemployment, growth.","1120_04"),
   ("GDP","The market value of all final goods and services produced within a country in a given period: Y = C + I + G + NX.","1120_05"),
   ("Nominal vs real GDP","Nominal GDP uses current prices; real GDP values output at base-year prices, so it only reflects changes in quantities.","1120_09"),
   ("GDP deflator","DEF_t = (nominal GDP_t / real GDP_t) × 100: the price level of domestically produced final goods.","1120_13")]),
 ("T29","macro","Inflation measurement: CPI vs deflator",["1120:16-24"],[
   ("Inflation rate","π_t = (P_t − P_{t−1}) / P_{t−1} × 100 using either the deflator or the CPI.","1120_17"),
   ("CPI","Cost of a fixed basket of consumer goods relative to the base year: CPI_t = (Σ P_t Q_b / Σ P_b Q_b) × 100.","1120_20"),
   ("CPI critiques","Substitution bias (fixed basket ignores substitution), new goods, quality changes; CPI may overstate inflation.","1120_24")]),
 ("T30","macro","Unemployment",["1125:2-17"],[
   ("Labor-market definitions","Unemployed: without a job, available and actively searched in the last four weeks. Labor force = employed + unemployed.","1125_04"),
   ("Rates","Unemployment rate = unemployed / labor force × 100. Participation rate = labor force / adult population × 100.","1125_05"),
   ("Natural vs cyclical","Unemployment rate = natural rate + cyclical rate. Cyclical unemployment comes from the business cycle.","1125_11"),
   ("Frictional and structural","Frictional: temporary, from search. Structural: persistent excess labor supply from mismatch, minimum wages, unions, efficiency wages.","1125_15")]),
 ("T31","macro","Money, banking and the Fed",["1125:18-23","1202:2-23"],[
   ("Functions of money","Medium of exchange, unit of account, store of value.","1125_19"),
   ("Kinds of money","Commodity money (gold coins), convertible money, fiat money (value from general acceptance, e.g. modern dollars).","1202_06"),
   ("M1 and M2","M1 = currency + demand deposits + other liquid deposits. M2 = M1 + small time deposits + retail money market funds. Credit cards are not money.","1202_07"),
   ("Monetary base","B = currency held by the public C + bank reserves R.","1202_14"),
   ("Reserve ratio and money multiplier","r = R/D. With no cash held, m = M/B = 1/r.","1202_16"),
   ("The Fed","Dual mandate: maximum employment and price stability (2% target). The FOMC sets a target range for the federal funds rate.","1202_21")]),
 ("T32","macro","Inflation: quantity theory, neutrality and costs",["1204:3-17","1207:2-7"],[
   ("Value of money","1/P: when the price level rises, each dollar buys fewer goods.","1204_05"),
   ("Classical dichotomy and neutrality","Nominal and real variables are affected by different factors; in the long run money affects only nominal variables.","1204_10"),
   ("Quantity equation","M · v = P · Y. With v stable and Y fixed in the long run, a rise in M raises P proportionally.","1204_12"),
   ("Costs of inflation","Shoeleather costs, menu costs, misallocation from relative-price swings, tax distortions, arbitrary redistribution of wealth.","1204_15"),
   ("Fisher equation","r ≈ i − π. Unexpectedly high inflation transfers wealth from lenders to borrowers.","1207_05"),
   ("Inflation tax","Printing money to fund spending lowers the value of money held by everyone: an implicit tax.","1207_06")]),
 ("T33","macro","Aggregate demand and aggregate supply",["1207:8-25","1209:2-12"],[
   ("Why AD slopes down","Wealth effect, interest-rate effect, exchange-rate effect.","1207_15"),
   ("AD shifters","Changes in C, I, G or NX at a given price level (wealth, taxes, expectations, monetary policy, government spending, foreign demand).","1207_17"),
   ("LRAS","Vertical at the natural level of output Y_N, set by labor, capital, technology and natural resources.","1209_03"),
   ("SRAS","Upward sloping: Y = Y_N + α(P − P^e); explained by sticky wages, sticky prices and misperceptions.","1209_04"),
   ("Supply shocks","Technology or resource changes shift SRAS and LRAS; expected prices or temporary cost shocks (oil) shift only SRAS → stagflation.","1209_07"),
   ("AD shock in the long run","After an AD shock, wages and expectations adjust and SRAS shifts back: output returns to Y_N, but the price level changes permanently.","1209_12")]),
 ("T34","macro","Stabilization: monetary and fiscal policy",["1209:13-20"],[
   ("Stabilization policy","After a negative AD shock, either wait for SRAS to adjust or use policy to shift AD back.","1209_13"),
   ("Supply-shock trade-off","A negative AS shock creates a conflict between price stability and full employment.","1209_14"),
   ("Monetary policy and lags","The Fed lowers rates to raise investment and consumption; the outside lag can be 1–2 years.","1209_16"),
   ("Fiscal policy","Raise G or cut T to shift AD out; long inside lags from the political process.","1209_17"),
   ("Automatic stabilizers","Taxes and transfers that change automatically with GDP (income taxes, unemployment insurance).","1209_19")]),
]
PARTS = {"pre":"Micro before the midterm (≈30% of the final)","post":"Micro after the midterm","macro":"Macro"}
