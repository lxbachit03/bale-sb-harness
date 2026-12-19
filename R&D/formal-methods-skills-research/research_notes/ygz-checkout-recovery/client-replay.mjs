// Exercise the actual client polling helper against captured controller decisions.
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [root, captured] = process.argv.slice(2);
const url = pathToFileURL(resolve(root, 'apps/client/src/infrastructure/services/confirm-checkout.ts'));
const { awaitCheckout } = await import(url.href);
const { cases } = JSON.parse(await readFile(captured, 'utf8'));
const results = await Promise.all(cases.filter(c => c.pending.Http === 202).map(async c => {
   // Stored observations omit generated UUIDs and link values. Use the label as a stable correlation ID.
   const project = response => ({
      order_id: c.label,
      status: response.State,
      payment_redirect_url: null,
      order_details_redirect_url: null,
   });
   let reads = 0;
   const outcome = await awaitCheckout(project(c.pending), async id => {
      if (id !== c.label || ++reads > 1) throw new Error('Unexpected status request');
      return project(c.poll);
   }, new AbortController().signal);
   if (reads !== 1 || outcome.status !== c.poll.State) throw new Error(c.label);
   return outcome.status;
}));
console.log(JSON.stringify({ polled: results.length, confirmed: results.filter(s => s === 'Confirmed').length,
   failed: results.filter(s => s === 'Failed').length }));
