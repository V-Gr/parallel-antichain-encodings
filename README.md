# Incomparable encodings on four lanes

**Victor-Gabriel Grange** · Research preprint · [Read the paper](Antichains.pdf) · [Verification code](verify.py)

**219 rounds are enough to encode every 128-bit message under the fixed-group rules below. Even the best possible encoding needs at least 219 rounds in the worst case.**

The main result is the proof that **218 rounds cannot work**. It rules out every encoding that meets the constraints, including ones that assign very different amounts of work to different messages.

## What does a round mean?

Each message gets a unique list of 24 numbers from 0 to 63. Each number specifies how many sequential steps a job needs. Four lanes can each perform one step per round.

With fixed groups, four jobs start together and the next group waits for the slowest job. A group with lengths `[8, 2, 1, 1]` takes eight rounds. Three lanes sit idle for much of that time. Across six groups, the cost is the sum of the six group maxima.

There is one more rule. For every pair of messages, each list must beat the other in at least one position. For example, `[2, 5]` and `[4, 3]` qualify because the larger entry switches sides. The pair `[2, 5]` and `[4, 6]` fails because the second list dominates the first. A collection satisfying this rule is called an **antichain**.

## Why one round changes the answer

We need at least $2^{128}$ mutually incomparable lists, one per message. The proof approaches this threshold from both sides.

| What we counted | Number of lists |
| --- | ---: |
| Upper bound for any antichain at 218 rounds | 325788228168032616560665526209881365522 |
| Required for all 128-bit messages | 340282366920938463463374607431768211456 |
| Explicit antichain available at 219 rounds | 348155610059883614137053113518962579840 |

**At 219 rounds**, take all lists that fit the budget and sum to 521. Two distinct lists with the same sum cannot dominate each other. Increasing one entry requires decreasing another. Counting these lists gives more than enough for every message.

**At 218 rounds**, counting lists with a single sum would leave a loophole. An encoding could mix many sums. The proof closes that loophole by partitioning all feasible lists into disjoint boxes.

1. For each of the first five groups, record its maximum and the first position where that maximum occurs. This fixes one entry and gives each remaining entry an independent range.
2. Keep the sixth group intact. If the first five groups consume 180 rounds, for example, every entry in the last group can independently range from 0 to 38.
3. Within each box, a classical result on products of chains gives the largest possible antichain by counting a middle layer. Add these sizes across all boxes.

The sum can overestimate what is achievable because lists from different boxes may dominate each other. **Even that generous upper bound falls short.** This proves optimality without computing the exact largest antichain at 218 rounds.

## What changes when lanes can be reassigned?

| Scheduling rule | Minimum worst-case rounds |
| --- | ---: |
| Six fixed groups of four | **219** |
| Sort each list by length, then group consecutive jobs | **135–141** |
| Pause and move jobs freely between lanes, with at most one step per job per round | **114** |

These figures compare separately optimized encodings. For example, the 521-step construction above would still need at least 131 rounds on four fully occupied lanes. Reaching 114 requires a different encoding.

The motivation comes from [hash-based signature verification](https://opencryptology.org/2025/889), where several hash chains can advance in parallel. The 105-round gap quantifies the effect of scheduling freedom in this model. Actual performance depends on encoding, data movement and hardware costs. The paper provides no timing benchmarks or cryptographic security proof. The 128 bits specify the message length.

## Reproduce the calculations

Run the following command from the repository root with Python 3.9 or later. Only the standard library is required.

```sh
python3 verify.py
```

Compare `box bound` and `fixed layer` with the first and last rows of the counting table. The `flex`, `projection` and `sorted layer` outputs correspond to Section 3 of the paper. Section 4 explains how the program computes the coefficients.

## Independent review welcome

The exact sorted-group optimum remains open in this paper. I would especially welcome independent checks of the five-group partition, alternative implementations of the count, and references to earlier work that establishes the same bound.

**Author disclosure.** I used AI extensively for the mathematical reasoning, code and writing. I estimate that I understand about half of the mathematics, possibly less. I welcome corrections and have not established that the result is original.
