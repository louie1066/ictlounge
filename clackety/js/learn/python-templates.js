// js/learn/python-templates.js
// Owner: task 14. One Python template for every block (docs/BLOCKS.md, Python column). Headless.
// A template is fn(g, node). Statements give a line, or lines and arms; values give text or {code, prec};
// starting blocks give the name of their function.
(function (C) {
  'use strict';

  const def = C.Python.define;
  const P = C.Python.PREC;
  const piece = (code, prec) => ({ code, prec });

  // A block that is one call: each argument is [input or field name, how to write it].
  function call(type, fn, ...args) {
    def(type, (g, node) => fn + '(' + args.map(([name, how]) => {
      if (how === 'label') return g.str(g.label(g.field(node, name)));
      if (how === 'field') return g.str(g.field(node, name));
      return g[how](node, name);
    }).join(', ') + ')');
  }

  // ---------- Events ----------
  def('ev_go', () => 'when_go');
  def('ev_key', (g, node) => 'when_' + g.field(node, 'KEY').replace(/[^a-z0-9]/g, '') + '_pressed');
  def('ev_click', () => 'when_clicked');
  def('ev_message', (g, node) => {
    const words = g.label(g.field(node, 'MESSAGE')).normalize('NFKC').toLowerCase().normalize('NFKC')
      .trim().replace(/[\s-]+/g, '_').replace(/[^\p{XID_Continue}]/gu, '');
    return 'when_i_hear_' + (words || 'message');
  });
  call('ev_send', 'send', ['MESSAGE', 'label']);
  call('ev_send_wait', 'send_and_wait', ['MESSAGE', 'label']);

  // ---------- Motion ----------
  call('mo_forward', 'forward', ['DISTANCE', 'num']);
  call('mo_back', 'back', ['DISTANCE', 'num']);
  call('mo_left', 'left', ['ANGLE', 'num']);
  call('mo_right', 'right', ['ANGLE', 'num']);
  call('mo_set_heading', 'setheading', ['ANGLE', 'num']);

  // The mouse, a random place or a sprite, as a position.
  function place(g, node) {
    const target = g.field(node, 'TARGET');
    if (target === '_mouse_') return 'mouse_position()';
    if (target === '_random_') return 'random_position()';
    return 'position_of(' + g.str(g.label(target)) + ')';
  }
  def('mo_look_at', (g, node) => 'setheading(towards(' + place(g, node) + '))');
  call('mo_jump_xy', 'goto', ['X', 'num'], ['Y', 'num']);
  def('mo_jump_to', (g, node) => 'goto(' + place(g, node) + ')');
  call('mo_slide_xy', 'slide_to', ['X', 'num'], ['Y', 'num'], ['SECS', 'num']);
  call('mo_set_x', 'setx', ['X', 'num']);
  def('mo_add_x', (g, node) => 'setx(xcor() + ' + g.num(node, 'DX', P.MULTIPLY) + ')');
  call('mo_set_y', 'sety', ['Y', 'num']);
  def('mo_add_y', (g, node) => 'sety(ycor() + ' + g.num(node, 'DY', P.MULTIPLY) + ')');
  def('mo_bounce', () => 'bounce_off_edges()');
  call('mo_turn_style', 'turn_style', ['STYLE', 'field']);
  def('mo_x', () => 'xcor()');
  def('mo_y', () => 'ycor()');
  def('mo_heading', () => 'heading()');

  // ---------- Looks ----------
  call('lo_say', 'say', ['TEXT', 'text']);
  call('lo_say_for', 'say_for', ['TEXT', 'text'], ['SECS', 'num']);
  call('lo_think', 'think', ['TEXT', 'text']);
  call('lo_costume', 'costume', ['COSTUME', 'label']);
  def('lo_next_costume', () => 'next_costume()');
  call('lo_backdrop', 'backdrop', ['BACKDROP', 'label']);
  def('lo_next_backdrop', () => 'next_backdrop()');
  call('lo_set_size', 'set_size', ['SIZE', 'num']);
  call('lo_add_size', 'grow', ['SIZE', 'num']);
  def('lo_show', () => 'showturtle()');
  def('lo_hide', () => 'hideturtle()');
  def('lo_size', () => 'my_size()');

  // ---------- Sound ----------
  call('sn_play', 'play_sound', ['SOUND', 'label']);
  call('sn_play_wait', 'play_sound_and_wait', ['SOUND', 'label']);
  call('sn_note', 'play_note', ['NOTE', 'num'], ['SECS', 'num']);
  call('sn_volume', 'set_volume', ['VOLUME', 'num']);
  def('sn_stop', () => 'stop_sounds()');

  // ---------- Control ----------
  call('ct_wait', 'wait', ['SECS', 'num']);
  def('ct_repeat', (g, node) => {
    const times = g.num(node, 'TIMES');
    const i = g.loopVar();
    return ['for ' + i + ' in range(' + times + '):', g.body(node, 'DO')];
  });
  def('ct_forever', (g, node) => ['while True:', g.body(node, 'DO')]);
  def('ct_if', (g, node) => ['if ' + g.bool(node, 'COND') + ':', g.body(node, 'DO')]);
  def('ct_if_else', (g, node) => ['if ' + g.bool(node, 'COND') + ':', g.body(node, 'DO'), 'else:', g.body(node, 'ELSE')]);
  def('ct_until', (g, node) => ['while not ' + g.bool(node, 'COND', P.NOT) + ':', g.body(node, 'DO')]);
  def('ct_wait_until', (g, node) => ['while not ' + g.bool(node, 'COND', P.NOT) + ':', ['wait(0.03)']]);
  def('ct_count', (g, node) => {
    const from = g.num(node, 'FROM');
    const to = g.plusOne(node, 'TO');
    const name = g.name(g.field(node, 'VAR'));
    g.uses(name);
    return ['for ' + name + ' in range(' + from + ', ' + to + '):', g.body(node, 'DO')];
  });
  def('ct_stop', (g, node) => {
    const what = g.field(node, 'WHAT');
    if (what === 'script') return 'return';
    // Nothing can go below this block, so the script ends here too.
    return what === 'others' ? ['stop_other_scripts()', 'return'] : 'stop_everything()';
  });
  call('ct_clone', 'make_clone', ['TARGET', 'label']);
  def('ct_clone_start', () => 'when_clone_begins');
  def('ct_clone_remove', () => 'remove_clone()');

  // ---------- Sensing ----------
  call('se_touch_sprite', 'touching', ['TARGET', 'label']);
  def('se_touch_edge', () => 'touching_edge()');
  call('se_touch_colour', 'touching_colour', ['COLOUR', 'colour']);
  call('se_key', 'key_down', ['KEY', 'field']);
  def('se_mouse_down', () => 'mouse_down()');
  def('se_mouse_x', () => 'mouse_x()');
  def('se_mouse_y', () => 'mouse_y()');
  def('se_ask', (g, node) => {
    const question = g.text(node, 'QUESTION');
    g.usesAnswer(true);
    return 'answer = textinput("Question", ' + question + ')';
  });
  def('se_answer', g => { g.usesAnswer(false); return 'answer'; });
  def('se_timer', () => 'timer()');
  def('se_timer_reset', () => 'restart_timer()');
  def('se_distance', (g, node) => 'distance(' + place(g, node) + ')');

  // ---------- Operators ----------
  // The right-hand side needs one level more, so the brackets always follow the way the blocks are nested.
  function sum(type, sign, prec) {
    def(type, (g, node) => piece(g.num(node, 'A', prec) + ' ' + sign + ' ' + g.num(node, 'B', prec + 1), prec));
  }
  sum('op_add', '+', P.ADD);
  sum('op_subtract', '-', P.ADD);
  sum('op_multiply', '*', P.MULTIPLY);
  sum('op_divide', '/', P.MULTIPLY);
  sum('op_remainder', '%', P.MULTIPLY);
  def('op_random', (g, node) => {
    g.import('from random import randint');
    return 'randint(' + g.num(node, 'A') + ', ' + g.num(node, 'B') + ')';
  });

  // Comparisons would chain in Python, so a comparison inside one is put in brackets.
  function compare(type, sign) {
    def(type, (g, node) => piece(
      g.any(node, 'A', P.COMPARE + 1) + ' ' + sign + ' ' + g.any(node, 'B', P.COMPARE + 1), P.COMPARE));
  }
  compare('op_equals', '==');
  compare('op_less', '<');
  compare('op_greater', '>');

  function logic(type, word, prec) {
    def(type, (g, node) => piece(g.bool(node, 'A', prec) + ' ' + word + ' ' + g.bool(node, 'B', prec), prec));
  }
  logic('op_and', 'and', P.AND);
  logic('op_or', 'or', P.OR);
  def('op_not', (g, node) => piece('not ' + g.bool(node, 'A', P.NOT), P.NOT));
  def('op_bool', (g, node) => g.field(node, 'VALUE') === 'true' ? 'True' : 'False');

  def('op_join', (g, node) => {
    // str("x") is just "x".
    const part = name => g.lit(node, name) !== undefined || !node.inputs[name]
      ? g.text(node, name) : 'str(' + g.text(node, name) + ')';
    return piece(part('A') + ' + ' + part('B'), P.ADD);
  });
  def('op_letter', (g, node) => g.text(node, 'TEXT', P.ATOM) + '[' + g.minusOne(node, 'N') + ']');
  def('op_length', (g, node) => 'len(' + g.text(node, 'TEXT') + ')');
  def('op_round', (g, node) => 'round(' + g.num(node, 'N') + ')');

  // ---------- Data ----------
  const variable = (g, node) => g.name(g.field(node, 'VAR'));
  const list = (g, node) => g.name(g.field(node, 'LIST'));

  def('va_get', variable);
  def('va_set', (g, node) => {
    const value = g.any(node, 'VALUE');
    const name = variable(g, node);
    g.uses(name);
    return name + ' = ' + value;
  });
  def('va_add', (g, node) => {
    const amount = g.num(node, 'AMOUNT');
    const name = variable(g, node);
    g.uses(name);
    return name + ' += ' + amount;
  });
  def('va_show', (g, node) =>
    (g.field(node, 'SHOW') === 'hide' ? 'hide' : 'show') + '_variable(' + g.str(g.label(g.field(node, 'VAR'))) + ')');
  def('li_get', list);
  def('li_add', (g, node) => list(g, node) + '.append(' + g.any(node, 'ITEM') + ')');
  def('li_delete', (g, node) => list(g, node) + '.pop(' + g.minusOne(node, 'N') + ')');
  def('li_clear', (g, node) => list(g, node) + '.clear()');
  def('li_replace', (g, node) => list(g, node) + '[' + g.minusOne(node, 'N') + '] = ' + g.any(node, 'ITEM'));
  def('li_item', (g, node) => list(g, node) + '[' + g.minusOne(node, 'N') + ']');
  def('li_length', (g, node) => 'len(' + list(g, node) + ')');
  def('li_contains', (g, node) => piece(g.any(node, 'ITEM', P.COMPARE + 1) + ' in ' + list(g, node), P.COMPARE));
  def('li_show', (g, node) =>
    (g.field(node, 'SHOW') === 'hide' ? 'hide' : 'show') + '_list(' + g.str(g.label(g.field(node, 'LIST'))) + ')');

  // ---------- My Blocks ----------
  def('my_define', (g, node) => g.blockName(node));
  def('my_call', (g, node) => g.blockName(node) + '(' + g.args(node).join(', ') + ')');
  // Outside its own define a parameter block gives 0 or false, as when the program runs.
  def('my_arg', (g, node) => g.param(node) || '0');
  def('my_arg_bool', (g, node) => g.param(node) || 'False');

  // ---------- Pen ----------
  def('pe_down', () => 'pendown()');
  def('pe_up', () => 'penup()');
  def('pe_clear', () => 'clear()');
  call('pe_colour', 'pencolor', ['COLOUR', 'colour']);
  call('pe_shift_colour', 'shift_colour', ['AMOUNT', 'num']);
  call('pe_width', 'pensize', ['WIDTH', 'num']);
  def('pe_stamp', () => 'stamp()');
})(globalThis.Clackety = globalThis.Clackety || {});
