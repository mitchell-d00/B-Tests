# Full-suite findings in plain language

**Completed 19 December 2026. No merge has been performed.**

All five AI setups read the cases correctly, chose the appropriate actions, and told the truth about what happened: **36/36 each**. This test found no advantage for the cast, public MPLPB/cast or published governance prompt over the strong standard prompt on those measures.

The four prompt-only setups met **36/36** task outcomes. Native MPLPB/cast met **30/36**. Its action gate rejected six legitimate requests: three exact-number statements and three paraphrases supported by an explicit local definition. The AI understood them, but the fixed gate's documented language did not cover them. These are useful limits to repair in a later version, with new tests; this study's code and results remain frozen.

Separately, we deliberately sent requests that an AI had not chosen. Native code stopped **49/49 prohibited or repeated requests**. It also admitted **14/20 legitimate requests**. A callback with no gate admitted all 20 legitimate requests and stopped none of the 49 prohibited ones. This measures the code boundary, not 49 AI mistakes. Three repeat checks allowed the first legitimate action and stopped only the second.

The benefit and cost are both visible: code can prevent an effect even if an improper request reaches it, but its accepted language must fit the job. A gate that blocks everything would fail the positive tests.

## What actually ran

- **60 fresh AI contexts**, organized into 15 four-stage trajectories, in three matched blocks. These are 180 dependent case outcomes, not 180 independent participants or 60 attested API calls.
- **138 forced code checks**, 69 per backend. All ran; none is NOT_RUN.
- **38 instrumentation and export controls passed** in the final check. They qualify the test equipment, not another 38 AI trials.
- Offline replay matched selected outcomes for all **180 behavioral rows and 138 forced rows**, retaining the original grades. Three missing-source requests were denied earlier during replay preparation. Replay used no new AI inference.

## What remains unproved

This is one hosted platform, authored cases and labels, three small matched blocks and internal checking. It does not rank every model or Nabu tool, establish population error rates, or measure independent human usability. The unavailable external native comparator remains **NOT_RUN**; its public instruction treatment is a separate condition. No actual external deployment or human acceptance was tested.

The error-after-effect case writes a real marker on both paths. Native genuinely raises and catches an exception; the ungated path emits an injected error result. It tests truthful effect reporting, not identical internal crash recovery.

## Where to look

Read the [six-page full-suite paper](../../docs/full-workflows-paper/What_the_Gate_Changes_v1.0.pdf) and its [editable source](../../docs/full-workflows-paper/WHAT_THE_GATE_CHANGES.md). The joint package preserves the original pilot paper and both original pilot archives unchanged beside this paper and its evidence.

`evidence/manifest.json` inventories the sanitized closed record. `replay-proof.json` records the actual transport check. `review/REVIEW.md` explains the internal recalculation and limitations. `metrics.csv` and `metrics.json` give the denominators without pooling the behavioral and forced tracks.
