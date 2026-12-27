// js/blocks/fields.js
// Owner: task 4. Custom Blockly fields: variable and list names, and the pick fields for costumes,
// sounds and other sprites. Browser only (needs Blockly). C.Fields.install(Blockly) once, then C.Fields.make.
(function (C) {
  'use strict';

  let B = null;
  let FieldName = null;
  let FieldPick = null;
  let colourRegistered = false;

  // Makes a field for an argument (or a shadow): { kind, value, options, source }. Shadow kinds are
  // num, text, colour and note; field kinds are drop, pick, var, list and message.
  function make(arg) {
    switch (arg.kind) {
      case 'num':
        return new B.FieldNumber(arg.value);
      case 'text':
        return new B.FieldTextInput(arg.value);
      case 'colour':
        return new globalThis.FieldColour(arg.value);
      case 'note':
      case 'drop': {
        const field = new B.FieldDropdown(arg.options);
        field.setValue(arg.value);
        return field;
      }
      case 'pick': {
        const field = new FieldPick(arg.source);
        field.setValue(arg.value);
        return field;
      }
      case 'var':
        return new FieldName(null, undefined, [''], '');
      case 'list':
        return new FieldName(null, undefined, ['list'], 'list');
      case 'message':
        return new FieldName(null, undefined, ['message'], 'message');
      default:
        throw new Error('C.Fields: no field for ' + arg.kind);
    }
  }

  function install(Blockly) {
    if (B) return;
    B = Blockly;

    // The Blockly colour field, from the vendored package (it sets window.FieldColour).
    if (!colourRegistered && typeof globalThis.registerFieldColour === 'function') {
      globalThis.registerFieldColour();
      colourRegistered = true;
    }

    // A variable, list or message picker without Blockly's own rename and delete items.
    FieldName = class extends B.FieldVariable {
      getOptions(useCache) {
        return super.getOptions(useCache).filter(function (o) {
          return o === 'separator' || (o[1] !== 'RENAME_VARIABLE_ID' && o[1] !== 'DELETE_VARIABLE_ID');
        });
      }
      static fromJson(o) {
        return new this(o.variable, undefined, o.variableTypes, o.defaultType, o);
      }
    };
    B.fieldRegistry.register('field_cl_var', FieldName);

    // A pick from a source (see C.Blocks.optionsFor). A value the source no longer has stays,
    // shown as "(missing)", so opening an old project never changes it.
    FieldPick = class extends B.FieldDropdown {
      constructor(source, cfg) {
        super(function () {
          const list = C.Blocks.optionsFor(source).slice();
          const current = this.pick_;
          if (current && !list.some(function (o) { return o[1] === current; })) {
            list.push(['(missing)', current]);
          }
          return list.length ? list : [['(none)', '']];
        }, undefined, cfg);
      }
      doClassValidation_(value) {
        if (typeof value !== 'string') return null;
        this.pick_ = value;
        this.getOptions(false);
        return value;
      }
      static fromJson(o) {
        return new FieldPick(o.source, o);
      }
    };
    B.fieldRegistry.register('field_cl_pick', FieldPick);
  }

  C.Fields = { install: install, make: make };
})(globalThis.Clackety = globalThis.Clackety || {});
