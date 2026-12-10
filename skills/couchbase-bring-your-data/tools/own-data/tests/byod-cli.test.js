import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
function fixture(){const dir=fs.mkdtempSync(path.join(os.tmpdir(),'byod-test-'));const c=JSON.parse(fs.readFileSync(path.join(root,'examples/byod/config.example.json')));const config=path.join(dir,'config.json');fs.writeFileSync(config,JSON.stringify(c));return {dir,c,config};}
function run(args){return spawnSync(process.execPath,['scripts/byod.mjs',...args],{cwd:root,encoding:'utf8',env:{PATH:process.env.PATH}});}
test('preview and doctor work without credentials, outputs are private',()=>{const f=fixture();try{const out=path.join(f.dir,'preview.json');const r=run(['preview','--config',f.config,'--input','examples/byod/data.example.csv','--out',out]);assert.equal(r.status,0,r.stderr);assert.equal(JSON.parse(r.stdout).networkCalls,0);assert.equal(fs.statSync(out).mode&0o777,0o600);assert.equal(run(['doctor','--config',f.config]).status,0);f.c.mapping.text=[];fs.writeFileSync(f.config,JSON.stringify(f.c));assert.equal(run(['doctor','--config',f.config]).status,1);}finally{fs.rmSync(f.dir,{recursive:true,force:true});}});
test('bad row gives its number without exposing the row content',()=>{const f=fixture();try{const input=path.join(f.dir,'data.json');fs.writeFileSync(input,JSON.stringify([{article_number:'secret-canary',body_text:3}]));const r=run(['preview','--config',f.config,'--input',input,'--out',path.join(f.dir,'out.json')]);assert.equal(r.status,1);assert.match(r.stderr,/row 1/i);assert(!r.stderr.includes('secret-canary'));}finally{fs.rmSync(f.dir,{recursive:true,force:true});}});
