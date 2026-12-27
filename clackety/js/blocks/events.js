// js/blocks/events.js
// Owner: task 4. Events blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'ev_go', cat: 'events', shape: 'hat',
    rows: ['when Go is pressed'], args: {},
    tip: 'Starts this script when Go is pressed. A sprite can have as many of these as you like.'
  });

  C.Blocks.define({
    type: 'ev_key', cat: 'events', shape: 'hat',
    rows: ['when the {KEY} key goes down'],
    args: { KEY: { kind: 'drop', options: C.Blocks.keyOptions(), value: 'space' } },
    tip: 'Starts this script each time the key is pressed. Choose “any” for every key in the list.'
  });

  C.Blocks.define({
    type: 'ev_click', cat: 'events', shape: 'hat',
    rows: ['when someone clicks me'], args: {},
    tip: 'Starts this script when you click or tap me. On the stage, it starts when you click where there is no sprite.'
  });

  C.Blocks.define({
    type: 'ev_message', cat: 'events', shape: 'hat',
    rows: ['when I hear {MESSAGE}'],
    args: { MESSAGE: { kind: 'message' } },
    tip: 'Starts this script when that message is sent, whoever sends it.'
  });

  C.Blocks.define({
    type: 'ev_send', cat: 'events', shape: 'stack',
    rows: ['send out {MESSAGE}'],
    args: { MESSAGE: { kind: 'message' } },
    tip: 'Sends a message to every sprite and the stage, then carries on at once.'
  });

  C.Blocks.define({
    type: 'ev_send_wait', cat: 'events', shape: 'stack',
    rows: ['send out {MESSAGE} and wait till it is finished'],
    args: { MESSAGE: { kind: 'message' } },
    tip: 'Sends a message, then waits until every script it started has finished.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
