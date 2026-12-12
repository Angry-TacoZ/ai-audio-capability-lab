# Fresh-chat operator guide · Level 3

Use one new Codex chat per batch in the original project folder. A GitHub clone starts with only the public plan. Do not switch checkouts or open simultaneous sessions. Python 3.14 with requirements.txt installed is required. Use py -3.14 on Windows. Do not inspect earlier answers or the implementation while listening.

1. Run `py -3.14 level3.py status`. The local overlay under evidence/level3/batch-state takes precedence over the public STUDY_STATUS.json. If active or interrupted, stop and report the issue for review. If all complete, stop. Otherwise use the first pending batch number N. Verify the worktree is clean with git status --porcelain. Do not print diffs.
2. Run `py -3.14 level3.py start N` once. Keep the key digest. No material is presented yet.
3. For slots 0 through 5 use audio only. For slots 6 through 11 use images only. The identical instruction on every presentation is “Label the three pitches in time order using low, middle and high once each. If the item is unavailable, answer unavailable.” Never inspect frequencies, bytes, metadata, prior results or the schedule to infer labels. Do not replay or ask for feedback.
4. Run `py -3.14 level3.py next N` once per slot. Forward only the returned file to the supported input. For Codex functions.exec, use this helper once, replacing N with the batch number. It forwards a single item without printing encoded data.

```javascript
store("present3", `async n=>{
 const r=await tools.exec_command({cmd:"py -3.14 level3.py next "+n})
 if(r.exit_code!==0) throw Error("Dispatch failed. Stop.")
 const path=r.output.trim()
 if(path.endsWith(".png")) image((await tools.view_image({path})).image_url)
 else if(path.endsWith(".wav")){
   const wav=await tools.exec_command({cmd:"[Convert]::ToBase64String([IO.File]::ReadAllBytes('"+path.replaceAll("'","''")+"'))",max_output_tokens:150000})
   const b=wav.output.trim()
   if(wav.exit_code!==0 || b.length!==96060 || !b.startsWith("Ukl")) throw Error("Delivery failed")
   audio("data:audio/wav;base64,"+b)
 } else throw Error("Unexpected input")
}`)
await eval(load("present3"))(N)
```

5. After each item run `py -3.14 level3.py answer N SLOT LABEL LABEL LABEL` with the actual zero-based slot and first prediction, or use the single word unavailable. Confirm saved or locked before the next call to `await eval(load("present3"))(N)`. A failed item counts as unavailable. If the route cannot function or context is compromised, record an interruption instead of filling in guesses.
6. After slot 11 returns locked, run `py -3.14 level3.py finish N`. Verify status and summarize only that batch from evidence/level3/batch-NN/results.json. Check all six measured dB values. In the final response, include one table with separate columns for Native audio (audio), Visual (visual) and FFT baseline (fft). For each method report exact orders out of 6, exact-order accuracy, correct positions out of 18, invalid count and unavailable count. If any method is missing, flag it as unverified and keep its column. Record deviations and known model settings in a local session note in that folder. Stop before the next batch. Do not commit, upload or display secrets or local paths.

## Interrupted sessions

Use `py -3.14 level3.py interrupt N CATEGORY` for an active batch, with category delivery, context, technical or operator. Preserve files and explain what happened. Never clear a lock, reset state, reissue a dispatched slot or replace a batch automatically. A crash can leave a lock or partially created directory. Stop for manual inspection. The lock protects individual commands and exclusive file creation prevents overwrites. It is not an authentication boundary.

## Planning chat

After collection inspect local results and session notes, verify hashes, compare paired scores by noise level and document limitations. Review publication scope before copying any evidence or updating the dashboard. Never publish an active key or raw workspace.
