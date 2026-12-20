"""seg0 patches: menu-node hooks, ID bound raises, cave-0 helpers
(FX secondary session helpers; see src/asm/v34_helpers.s),
cache-sync entry disabled at 0xcf20d0 (known card-2 defect).

Each entry: (address, sha256(stock_bytes)[:16], new_bytes, note).
The builder verifies the stock slice hash before writing, so a
wrong input image fails instead of producing a corrupt package.
"""

PATCHES = [
    (0xb51098, "3bce1aed5c9366ac", bytes.fromhex("759b0aea"), 'hook:menu_get_set_530'),
    (0xb510b8, "3bce1aed5c9366ac", bytes.fromhex("5d9b0aea"), 'hook:menu_get_set_530'),
    (0xb51da0, "a373022c17560fa4", bytes.fromhex("f9970aea"), 'hook:menu_init'),
    (0xcf20d0, "3bce1aed5c9366ac", bytes.fromhex("1eff2fe1"), 'seg0 hook/node/bound patch'),
    (0xdf7c80, "8b312ca53d679834", bytes.fromhex(
        "30402de90040a0e10150a0e12100d9e5000050e31600000a1b0054e31800000a00009ae5e0129fe5010050e11400000a"
        "160054e30b00001ad0129fe5010050e10800001a08109ae5170051e30500002a102090e5811182e0041091e5a8229fe5"
        "020051e10600000a434f2ceb0000a0e33080bde81b0054e30100a0030000a0133080bde80100a0e33080bde870402de9"
        "0040a0e170129fe5010054e10300001a2210d9e5294f2ceb0000a0e37080bde85c129fe5010054e10a00001a54029fe5"
        "0050d0e50b60d0e50500a0e1464f2ceb0b00000a020056e3040056130060a0130560c9e7060000ea2100d9e5000050e3"
        "0300000a14129fe5010054e10000001a1d4f2ceb0100a0e37080bde80f402de92cd04de20000a0e328008de53c009de5"
        "f4119fe5010050e10b00001aec219fe52000d2e55a0050e30700001a0100a0e328008de50d10a0e10a30a0e3040092e4"
        "040081e4013053e2fbffff1a2c009de530109de534209de538309de50e0000eb28109de5000051e30800000a28008de5"
        "98219fe50d10a0e10a30a0e3040091e4040082e4013053e2fbffff1a28009de53ce09de540d08de21eff2fe1f04b2de9"
        "db67f5ea00502de912c200e30c0050e10800001a000051e30000a0130090bd1848c19fe52300dce5020050e304005013"
        "0000a0130090bde80050bde800482de99164f5ea00502de912c200e30c0050e10800001a000052e30400001a020051e3"
        "040051130010a01300c19fe52310cce50100a0e30090bde80050bde800482de97964f5eac0402de920502ceb4600d5e5"
        "170040e2010050e32500009a4400d5e5020050e32200000a4401d5e5010050e31f00000a9110d5e5070051e31c00002a"
        "5200d5e5020050e31900000a030050e31700000a0a0050e31500002a0020a0e3070050e3080050130120a00380309fe5"
        "0030d3e5020053e3040053130c00001a70009fe5040053e3120080026c104be20930a0e3f2c0d0e05cc2a0e1d060c1e1"
        "0c6096e0cc7fa7e0f860c1e0013053e2f7ffff1ac080bde83000e0fff0ffecff2800ecfff0ffe8ff28005b00c3ffe2ff"
        "daff4c00daffe2ffd2ff4c0080bb900134a3ee00ec9eaa019b2919015c1f5301584722017b472201687fdf002f001202"
        "0800000000000000bc53eb002c673e00bcdd7802bd"
    ), 'reclaim:raw_cave_revert; code:cave0_helpers; node:cce_node'),
    (0xe7c5f8, "472a30c85b476831", bytes.fromhex("00403e"), 'ptr:cap0'),
    (0xe7c888, "2e0cf36650c4cfa9", bytes.fromhex("74413e0002020000e8423e00030200005c443e"), 'ptr:cap1; ptr:cap2; ptr:cap3'),
    (0xe7cb3d, "b0f66adc83641586", bytes.fromhex("010001010101"), 'seg0 hook/node/bound patch'),
    (0xe7cb55, "b0f66adc83641586", bytes.fromhex("010001010101"), 'seg0 hook/node/bound patch'),
    (0xe7e511, "9138c91018252921", bytes.fromhex("010001010101000200000000010001010101"), 'cap:sat_mode1_flags; cap:sat_mode2_flags'),
    (0xe8de50, "400bfbae42ca9d58", bytes.fromhex("f45f3e0090073e"), 'ptr:bracket_node'),
    (0xeb53cc, "ae99f812daac99d9", bytes.fromhex("84663e00ccd97802"), 'ptr:iq_tab'),
    (0xebce0c, "1a725afa828e6a19", bytes.fromhex("34503e00f4503e"), 'ptr:main_node'),
    (0xed9f04, "5117764f0e99b351", bytes.fromhex("f45f3e0090073e"), 'ptr:bracket_node'),
    (0xedaabc, "e5144105a49eb587", bytes.fromhex("f45f3e00e4603e"), 'ptr:qgrid_node'),
    (0xedba08, "1a725afa828e6a19", bytes.fromhex("34503e00f4503e"), 'ptr:main_node'),
    (0xedbafc, "0575d667ef1cf58c", bytes.fromhex("f45f3e0090073e"), 'ptr:bracket_node'),
    (0xee5158, "ba14481045c58122", bytes.fromhex("74553e0034563e"), 'ptr:cedit_node'),
    (0xeea344, "38b9bcd780491a65", bytes.fromhex("b45a3e00745b3e"), 'ptr:qlist_node'),
    (0xf9a64c, "bdd73f1abd48bba3", bytes.fromhex("803b3e00803b3e00803b3e"), 'ptr:conv_main'),
    (0xf9a660, "f2ff941b5a25e99f", bytes.fromhex("c03d3e00c03d3e00c03d3e00c03d3e00c03d3e00c03d3e"), 'ptr:conv_brk'),
    (0xf9a6a4, "709e80c88487a241", bytes.fromhex("4c673e"), 'ptr:conv_slot530'),
]
