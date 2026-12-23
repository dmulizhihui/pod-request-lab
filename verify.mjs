import {execFileSync} from "node:child_process"
import {readFileSync} from "node:fs"
import assert from "node:assert/strict"
const cli = process.env.KNOLO_TEST_CLI ?? "node_modules/@knolo/cli/bin/knolo.mjs"
const run = (...args) => execFileSync(process.execPath,[cli,...args],{encoding:"utf8"})
run("verify","requests.v5")
for (const name of ["earlyproxy","warmstart","overlap"]) {
  for (const action of ["verify","cite"]) {
    const result=JSON.parse(run("receipt",action,name+".receipt.json","--pack","requests.v5"))
    if(action==="verify") assert.equal(result.ok,true)
    assert.deepEqual(result,JSON.parse(readFileSync(name+"."+action+".json","utf8")))
  }
  console.log(name,"verified and cited")
}
