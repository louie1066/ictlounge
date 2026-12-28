// js/blocks/myblocks.js
// My Blocks: the definition (my_define), its calls (my_call) and the parameter blocks
// (my_arg, my_arg_bool). Their shape comes from extraState, so this file supplies install(Blockly),
// which registers all four types once. Headless at load time; install is called from installAll.
(function (C) {
  'use strict';

  const MAX_PARAMS = 6;
  const PARAM_TYPES = ['number', 'text', 'true-false'];
  const VALUE_CHECK = ['Number', 'String', 'Boolean'];

  function tipOf(type) {
    const spec = C.Blocks.get(type);
    return spec ? spec.tip : '';
  }

  // Tidies a definition's extraState: at most 6 parameters, known types, text names.
  function cleanDefinition(state) {
    const s = state || {};
    const params = Array.isArray(s.params) ? s.params.slice(0, MAX_PARAMS) : [];
    const out = {
      id: String(s.id || ''),
      name: String(s.name || ''),
      params: params.map(function (p) {
        return {
          id: String(p.id || ''),
          name: String(p.name || ''),
          type: PARAM_TYPES.indexOf(p.type) === -1 ? 'number' : p.type
        };
      })
    };
    if (s.warp === true) out.warp = true;   // run without redrawing
    return out;
  }

  function cleanArg(state) {
    const s = state || {};
    return { defId: String(s.defId || ''), id: String(s.id || ''), name: String(s.name || '') };
  }

  function copy(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  // The head of a definition: define, its name, then each parameter in brackets.
  function defineShape(block) {
    const st = block.extra_;
    const head = block.appendDummyInput();
    head.appendField('define');
    if (st.name) head.appendField(st.name);
    st.params.forEach(function (p) { head.appendField('(' + p.name + ')'); });
    if (st.warp) head.appendField('· all at once');
  }

  // The head of a call: its name, then for each parameter a label and a value slot.
  function callShape(block) {
    const st = block.extra_;
    if (st.name) block.appendDummyInput().appendField(st.name);
    st.params.forEach(function (p) {
      block.appendDummyInput().appendField(p.name);
      const input = block.appendValueInput('P_' + p.id);
      if (p.type === 'true-false') {
        input.setCheck('Boolean');
        return;
      }
      input.setCheck(VALUE_CHECK);
      const shadow = p.type === 'number'
        ? { type: 'cl_number', fields: { NUM: 0 } }
        : { type: 'cl_text', fields: { TEXT: '' } };
      input.connection.setShadowState(shadow);
    });
  }

  // The label of a parameter block: just the parameter's name.
  function argShape(block) {
    const name = block.extra_.name;
    block.appendDummyInput().appendField(name || 'parameter');
  }

  // Rebuilds the inputs for the current extraState. Blocks plugged into a parameter that stays are kept.
  function rebuild(block, shape) {
    const kept = {};
    block.inputList.slice().forEach(function (input) {
      const child = input.connection && input.connection.targetBlock();
      if (child && !child.isShadow()) {
        child.unplug();
        kept[input.name] = child;
      }
    });
    while (block.inputList.length) {
      block.removeInput(block.inputList[0].name, true);
    }
    shape(block);
    Object.keys(kept).forEach(function (name) {
      const input = block.getInput(name);
      if (input && input.connection) input.connection.connect(kept[name].outputConnection);
    });
  }

  function install(B) {
    B.common.defineBlocks({
      my_define: {
        init: function () {
          this.extra_ = { id: '', name: '', params: [] };
          this.setStyle('cl_myblocks');
          C.Blocks.makeHat(this);
          this.setInputsInline(true);
          this.setNextStatement(true);
          this.setTooltip(tipOf('my_define'));
          rebuild(this, defineShape);
        },
        saveExtraState: function () { return copy(this.extra_); },
        loadExtraState: function (state) {
          this.extra_ = cleanDefinition(state);
          rebuild(this, defineShape);
        }
      },
      my_call: {
        init: function () {
          this.extra_ = { id: '', name: '', params: [] };
          this.setStyle('cl_myblocks');
          this.setInputsInline(true);
          this.setPreviousStatement(true);
          this.setNextStatement(true);
          this.setTooltip(tipOf('my_call'));
          rebuild(this, callShape);
        },
        saveExtraState: function () { return copy(this.extra_); },
        loadExtraState: function (state) {
          this.extra_ = cleanDefinition(state);
          rebuild(this, callShape);
        }
      },
      my_arg: {
        init: function () {
          this.extra_ = { defId: '', id: '', name: '' };
          this.setStyle('cl_myblocks');
          this.setInputsInline(true);
          this.setOutput(true, ['Number', 'String']);
          this.setTooltip(tipOf('my_arg'));
          rebuild(this, argShape);
        },
        saveExtraState: function () { return copy(this.extra_); },
        loadExtraState: function (state) {
          this.extra_ = cleanArg(state);
          rebuild(this, argShape);
        }
      },
      my_arg_bool: {
        init: function () {
          this.extra_ = { defId: '', id: '', name: '' };
          this.setStyle('cl_myblocks');
          this.setInputsInline(true);
          this.setOutput(true, 'Boolean');
          this.setTooltip(tipOf('my_arg_bool'));
          rebuild(this, argShape);
        },
        saveExtraState: function () { return copy(this.extra_); },
        loadExtraState: function (state) {
          this.extra_ = cleanArg(state);
          rebuild(this, argShape);
        }
      }
    });
  }

  C.Blocks.define({
    type: 'my_define', cat: 'myblocks', shape: 'hat',
    rows: ['define NAME (param) (param) …'], args: {}, custom: true, install: install,
    tip: 'The blocks below this are the steps of your own block. They run when you use that block.'
  });

  C.Blocks.define({
    type: 'my_call', cat: 'myblocks', shape: 'stack',
    rows: ['NAME param {P_id} …'], args: {}, custom: true, install: install,
    tip: 'Runs the steps of your own block, then carries on.'
  });

  C.Blocks.define({
    type: 'my_arg', cat: 'myblocks', shape: 'value',
    rows: ['NAME of the parameter'], args: {}, custom: true, install: install,
    tip: 'The value that was given to your block. It only works in the script below “define”.'
  });

  C.Blocks.define({
    type: 'my_arg_bool', cat: 'myblocks', shape: 'boolean',
    rows: ['NAME of the parameter'], args: {}, custom: true, install: install,
    tip: 'True or false, as given to your block. It only works in the script below “define”.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
