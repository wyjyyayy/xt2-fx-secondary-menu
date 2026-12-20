"""seg1 patches: FX Blue right-key secondary-menu stubs, per-film
FX memory, OSD logo trampolines, colour/FX matrix hooks.
Human-readable origins: src/asm/v26_stubs.s, osd_stubs.s,
v34_helpers.s (cave placement here is the byte-exact form).

Each entry: (address, sha256(stock_bytes)[:16], new_bytes, note).
The builder verifies the stock slice hash before writing, so a
wrong input image fails instead of producing a corrupt package.
"""

PATCHES = [
    (0x13dbb00, "6a7a2c3b230bc13d", bytes.fromhex("59be14ea"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1553e98, "bf45edbd11fc88ab", bytes.fromhex("583704e3223140e3120200e32310d3e501"), 'iq_disp_handler:0x1553e98'),
    (0x1553ebc, "9d7bd3ecebfad0c9", bytes.fromhex("7c3802"), 'iq_disp_handler:0x1553ebc'),
    (0x1553ec8, "5b7799f594562bc6", bytes.fromhex("2a11d3e501"), 'iq_disp_handler:0x1553ebc'),
    (0x156d0fc, "e746c8fa4adc4cbd", bytes.fromhex(
        "b8c3d0e1b8cac3e1bac3d0e1bacac3e1bcc3d0e1bccac3e1bec3d0e1becac3e1b0c4d0e1b0cbc3e1b2c4d0e1b2cbc3e1"
        "b4c4d0e1b4cbc3e1b6c4d0e1b6cbc3e1b8c4d0e1b8cbc3e1bac4d0e1bacbc3e1bcc4d0e1bccbc3e1bec4d0e1becbc3e1"
        "b0c5d0e1b0ccc3e1b2c5d0e1b2ccc3e1b4c5d0e1b4ccc3e1b6c5d0e1b6ccc3e1b8c5d0e1b8ccc3e1bac5d0e1baccc3e1"
        "bcc5d0e1bcccc3e1bec5d0e1beccc3e1b0c6d0e1b0cdc3e1b2c6d0e1b2cdc3e1b4c6d0e1b4cdc3e1b6c6d0e1b6cdc3e1"
        "b8c6d0e1b8cdc3e1bac6d0e1bacdc3e1bcc6d0e1bccdc3e1bec6d0e1becdc3e1b0c7d0e1b4cec3e1b2c7d0e1b6cec3e1"
        "b4c7d0e1b8cec3e1b6c7d0e1bacec3e1b8c7d0e1bccec3e1bac7d0e1becec3e1bcc7d0e1b0cfc3e1bec7d0e1b2cfc3e1"
        "b0c8d0e1b4cfc3e1b2c8d0e1b6cfc3e1b4c8d0e1b8cfc3e1b6c8d0e1bacfc3e1b8c8d0e1bccfc3e1bac8d0e1becfc3e1"
        "bc48"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d259, "559aead08264d579", bytes.fromhex("48"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d265, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d271, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d27d, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d289, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d295, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2a1, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2ad, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2b9, "df7e70e5021544f4", bytes.fromhex("49"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2c5, "6b23c0d5f35d1b11", bytes.fromhex("4a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2d1, "6b23c0d5f35d1b11", bytes.fromhex("4a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2dd, "6b23c0d5f35d1b11", bytes.fromhex("4a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d2e9, "ae3f4619b0413d70", bytes.fromhex("ca"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156d350, "f9049db22e752071", bytes.fromhex("b4d04de20140a0e1b4104be2b6204be2b8304be29f7a0eebb4004be2b6104be2b8"), 'seg1 FX-secondary/menu code cave or table'),
    (0x156fcec, "45220284b8ef6c9e", bytes.fromhex("1c700eeb"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1570668, "83cc4e0449f51f03", bytes.fromhex("0f6e0eea"), 'seg1 FX-secondary/menu code cave or table'),
    (0x157a5d8, "8634c20a644792b7", bytes.fromhex("b7450eea"), 'seg1 FX-secondary/menu code cave or table'),
    (0x157a5ec, "05448c92c9ea93ee", bytes.fromhex("b7450e"), 'seg1 FX-secondary/menu code cave or table'),
    (0x16793a8, "c8e7910bee3a7d26", bytes.fromhex("4f4a0a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x167944c, "bb9c409973c20335", bytes.fromhex("294a0a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x16c8aa4, "c39990946aa5ac50", bytes.fromhex("960c09"), 'seg1 FX-secondary/menu code cave or table'),
    (0x16e10a8, "7b12aa814320d084", bytes.fromhex("1fab08"), 'seg1 FX-secondary/menu code cave or table'),
    (0x16e18b4, "4416eef622705fab", bytes.fromhex("23a908"), 'seg1 FX-secondary/menu code cave or table'),
    (0x190b46c, "b7f064b4bd27a3d6", bytes.fromhex(
        "10582de9220100ea00c50ee388c240e3530fa0e3c50100eb348933ead4cf0ee388c240e3530fa0e3c00100eb568b33ea"
        "2ccb01e393c240e36400a0e3bb0100eb62a435eaa8c602e393c240e36400a0e3b60100ebcea635ea24c203e393c240e3"
        "6c00a0e3b10100eb3ba935ea9cce03e393c240e3990fa0e3ac0100eb9dac35ea000000003c0b00002c0b0000280b"
    ), 'osd:trampolines'),
    (0x190b51c, "6a4875ddaceaa91f", bytes.fromhex("240b300b340b380b400b440b480b4c0b500b540b580b"), 'osd:trampolines'),
    (0x190b900, "f0402756b4ecd3e4", bytes.fromhex(
        "2e472de90040a0e140929fe540a29fe52000d9e55a0050e30100000a5a00a0e3b002c9e10400a0e100109de5d3b0d3eb"
        "000050e30a00001a1c029fe50080d0e50bc0d0e50800a0e1470000eb0010a0030810d91701005ce10100000a0100a0e1"
        "3a0000eb0400a0e10e009de89f4cebeb0080a0e100009ae5e3b0d3eb000050e30f00000a0a0000ea0000a0e10000a0e1"
        "0000a0e10000a0e10000a0e10000a0e10000a0e10000a0e10000a0e10000a0e10000a0e100009ae5000090e5ff0000e2"
        "1718c9eb0800a0e12e47bde81098bde808009ae5030050e31eff2f2184219fe5800192e7010050e30400a00302004012"
        "8000a0110100c9e71eff2fe104e02de5030000eb2100c9e5240099e53c048ae504f09de450119fe540219fe51700a0e3"
        "043091e5020053e10030a00304308105081081e2010050e2f8ffff1a1eff2fe1020050e3040050130000a0131eff2fe1"
        "020050e3040050130000a0130010a0e1110200e30020a0e3b27fcbeafc209fe50130a0e31330a0e1020013e01eff2fe1"
        "ff562de9e8409fe5010000eaff562de9e0409fe5b4909fe5b4a09fe500009ae5bc109fe5010050e12500001a6008dae5"
        "010050e32200001a08509ae5170055e31f00002aa0609fe5856186e0000096e5a4109fe5001281e0087091e50700a0e1"
        "e1ffffeb1600000ac9ffffeb2100d9e5000050e3c0ffff1b0700d9e7d3ffffeb2270c9e50700d9e7ccffffeb1e10a0e3"
        "3110a0e1031001e23c049ae5240089e53c148ae534009fe5040086e52110c9e51600a0e32510a0e328a1f0ebebbbebeb"
        "ff96bde82ce09de52c408de5ff96bde858472201c0021801ffff5a009b29190180bb900134a3ee00089faa01b45a3e00"
        "0b38fc0028ff46017ce74601803b3e00090211020b0000000000000034a3ee00089faa01289faa010900000030532de9"
        "0c80a0e10090a0e1ff1000e201104be0d040c1e1000055e32b00001a00005ae32900000a130054e30b00000a230054e3"
        "2500002a98109fe5841081e0b010d1e1000051e32000000a3f2e88e2ff1481e3041082e502c0a0e3020000ea022b88e2"
        "342082e201c0a0e3010c19e3b461c201b671c201b471c211b661c211020c19e30500000ab811d2e1ff1461e2ff1881e2"
        "ff1c81e2fe1081e2b011c2e10200a0e1edb82eeb02005ce30500001a3f2e88e2c91200e3001f4fe3041082e500a0a0e3"
        "020000ea01a0a0e3000000ea00a0a0e33093bde8ecb49001"
    ), 'ptr:conv_v26_literal; ptr:qlist_v26_literal; v26:sweep23_rowguard23; v26:rowguard23'),
    (0x190bcbc, "875fd088c3e4fc6a", bytes.fromhex(
        "04b02de500b08de20030a0e33f30c0e543baf1ea112041e20d0052e36bbaf18a012082e23f20c0e50930a0e36abaf1ea"
        "1f0053e3bfb5f59aceb5f5ea1f0053e3f9b5f59a08b6f5ea120053e3cef3f63a1f0053e3ccf3f68a123043e2033083e0"
        "181005e33e1040e3b30091e1cdf3f6ea120053e31c55f73a1f0053e31a55f78a023043e21d3284e51f55f7ea100051e3"
        "1557f73a1d0051e31357f78a023081e20530c4e51857f7ea9130d5e5013043e20d0053e31a00008a0000a0e10000a0e1"
        "4400d5e5020050e31500000a4600d5e5170050e31200000a4401d5e5010050e30f00000a07002de9d00504e33e0040e3"
        "033183e0030180e06c104be20920a0e3f030d0e1020080e2003081e5c33fa0e1043081e5081081e2012052e2f7ffff1a"
        "0700bde84630d5e532b0d3ea70402de90040a0e10150a0e17f91f1eb5100d4e5000050e31c00000a4401d4e5010050e3"
        "1900000a4400d4e5020050e31600000a4600d4e5170050e31300000a9100d4e5010040e20d0050e30f00008a0000a0e1"
        "0000a0e1e81604e33e1040e3a820a0e3900200e0001081e00500a0e15420a0e3b030d1e1b030c0e1021081e2020080e2"
        "012052e2f9ffff1a0b0000ea381085e20260a0e30500a0e11c20a0e3b030d0e1b030c1e1020080e2021081e2012052e2"
        "f9ffff1a016056e2f5ffff1a7080bde830482de90cb08de2b0d04de20150a0e1b4104be2b6204be2b8304be2c6ffffeb"
        "b4204be20530a0e17c404be2b0c0d2e1bac4c3e1b803d2e1b608c3e1b007d2e1b20cc3e1b2c0d2e1bcc4c3e1ba03d2e1"
        "b808c3e1b207d2e1b40cc3e1042082e2043083e2040052e1efffff1ab82b5be1b228c5e1b63b5be1b438c5e1be2bc5e1"
        "b03cc5e1ba2fc5e1bc3fc5e10cd04be23088bde8c0402de95200d5e50820a0e3070050e308005013062042029110d5e5"
        "050051e304208202020050e3030050130420a003070051e30020a023173043e2010053e31c00009a4410d5e5020051e3"
        "4411d515010051131700000aa63902e3193140e30030d3e51410a0e33113a0e1010011e31000000a920303e0a330a0e1"
        "180053e304304302a00f09e3a80140e36c104be20920a0e3f2c0d0e09c030ce0ccc1a0e1d060c1e10c6096e0cc7fa7e0"
        "f860c1e0012052e2f6ffff1a4630d5e5c080bde8"
    ), 'bound:0x190bcd4; bound:0x190bcec; bound:0x190bcf8; bound:0x190bd0c'),
    (0x195e9b0, "9379f2726fc67439", bytes.fromhex("8cba90"), 'seg1 FX-secondary/menu code cave or table'),
    (0x195e9cc, "d3e8721444283bd7", bytes.fromhex("80ba90"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1a89fa0, "0a88111852095cae", bytes.fromhex("18000a00deff0a001c00daffecfff2ff22"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa90c8, "e37ce3b00a1f15b3", bytes.fromhex(
        "030000000000000001000000000000000e00000000000000180000000000000006000000000000000400000000000000"
        "19000000000000001a000000000000001b0000000000000002000000000000001c000000000000000d00000000000000"
        "0c0000000000000010000000000000001200000000000000110000000000000013000000000000000800000000000000"
        "0a0000000000000009000000000000000b000000000000000500000000000000feffff7f000000000f0600ff"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa91b0, "df3f619804a92fdb", bytes.fromhex("100600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa91e0, "df3f619804a92fdb", bytes.fromhex("110600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9210, "df3f619804a92fdb", bytes.fromhex("120600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9240, "df3f619804a92fdb", bytes.fromhex("250b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9270, "df3f619804a92fdb", bytes.fromhex("290b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa92a0, "df3f619804a92fdb", bytes.fromhex("2d0b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa92d0, "df3f619804a92fdb", bytes.fromhex("310b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9300, "df3f619804a92fdb", bytes.fromhex("350b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9330, "df3f619804a92fdb", bytes.fromhex("390b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9360, "df3f619804a92fdb", bytes.fromhex("3d0b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9390, "df3f619804a92fdb", bytes.fromhex("410b00ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa93c0, "df3f619804a92fdb", bytes.fromhex("130600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa93f0, "df3f619804a92fdb", bytes.fromhex("140600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9420, "df3f619804a92fdb", bytes.fromhex("150600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9450, "df3f619804a92fdb", bytes.fromhex("160600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9480, "df3f619804a92fdb", bytes.fromhex("170600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa94b0, "df3f619804a92fdb", bytes.fromhex("180600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa94e0, "df3f619804a92fdb", bytes.fromhex("190600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9510, "df3f619804a92fdb", bytes.fromhex("1a0600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9540, "df3f619804a92fdb", bytes.fromhex("1b0600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9570, "df3f619804a92fdb", bytes.fromhex("1c0600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa95a0, "df3f619804a92fdb", bytes.fromhex("1d0600ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa95d0, "1a5ce2eb33e4dcd8", bytes.fromhex(
        "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
        "0000000000000000030000000000000001000000000000000e0000000000000018000000000000000600000000000000"
        "040000000000000019000000000000001a000000000000001b0000000000000002000000000000001c00000000000000"
        "0d000000000000000c000000000000001000000000000000120000000000000011000000000000001300000000000000"
        "08000000000000000a0000000000000009000000000000000b000000000000000500000000000000feffff7f00000000"
        "00000000e10600ff9407"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa96f4, "b0f66adc83641586", bytes.fromhex("e20600ff9507"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9724, "b0f66adc83641586", bytes.fromhex("e30600ff9607"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9754, "b0f66adc83641586", bytes.fromhex("e40600ff9707"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9784, "b0f66adc83641586", bytes.fromhex("220b00ff950c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa97b4, "b0f66adc83641586", bytes.fromhex("260b00ff980c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa97e4, "b0f66adc83641586", bytes.fromhex("2a0b00ff9b0c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9814, "b0f66adc83641586", bytes.fromhex("2e0b00ff9e0c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9844, "b0f66adc83641586", bytes.fromhex("320b00ffa10c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9874, "b0f66adc83641586", bytes.fromhex("360b00ffa40c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa98a4, "b0f66adc83641586", bytes.fromhex("3a0b00ffa70c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa98d4, "b0f66adc83641586", bytes.fromhex("3e0b00ffaa0c"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9904, "b0f66adc83641586", bytes.fromhex("e50600ff9807"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9934, "b0f66adc83641586", bytes.fromhex("e60600ff9907"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9964, "b0f66adc83641586", bytes.fromhex("930600fff70a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9994, "b0f66adc83641586", bytes.fromhex("960600fff80a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa99c4, "b0f66adc83641586", bytes.fromhex("990600fff90a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa99f4, "b0f66adc83641586", bytes.fromhex("9c0600fffa0a"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9a24, "b0f66adc83641586", bytes.fromhex("9f0600ff9a07"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9a54, "b0f66adc83641586", bytes.fromhex("a10600ff9b07"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9a84, "b0f66adc83641586", bytes.fromhex("a30600ff9c07"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9ab4, "b0f66adc83641586", bytes.fromhex("a50600ff9d07"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9ae4, "b0f66adc83641586", bytes.fromhex("e70600ff9e07"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9b10, "eb6e7f3462b4b55e", bytes.fromhex(
        "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
        "00000000feffff7f000000000100000001000000feffff7f010000000300000013000000feffff7f13000000feffff7f"
        "03000000feffff7f030000000200000015000000feffff7f15000000feffff7f05000000feffff7f050000000a000000"
        "12000000feffff7f12000000feffff7ffeffff7ffeffff7ffeffff7f0600000007000000feffff7f0700000006000000"
        "08000000feffff7f080000000800000009000000feffff7f09000000070000000a000000feffff7f0a00000009000000"
        "0b000000feffff7f0b000000050000000c000000feffff7f0c000000040000000d000000feffff7f0d0000000b000000"
        "feffff7ffeffff7ffeffff7ffeffff7f0e000000feffff7f0e000000feffff7f0f000000feffff7f0f000000feffff7f"
        "10000000feffff7f10000000feffff7f11000000feffff7f11000000feffff7ffeffff7ffeffff7ffeffff7ffeffff7f"
        "feffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7ffeffff7f"
        "14000000feffff7f14000000feffff7f16000000feffff7f16000000feffff7f17000000feffff7f17000000feffff7f"
        "18000000feffff7f18000000feffff7f19000000feffff7f19000000feffff7fffff0000ffff0000ffff0000ffff"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9d27, "ea659cdc838619b3", bytes.fromhex(
        "01010101000300000002020202020202020100000000000001010101000b00000000000001010101000c000000000000"
        "010101010004"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9d68, "ac9ab7fef49ac432", bytes.fromhex(
        "0700000000000001010101000900000000000001010101000800000000000001010101000a0000000000000101010100"
        "0e00000000000001010101000f0000000000000101010100100000000000000101010100110000000000000101010100"
        "0500000000000001010101000d0000000000000101010100120000000000000101010100130000000000000101010100"
        "140000000000000101010100150000000000000101010100160000000000000101010100170000000000000101010100"
        "180000000000000101010100190000000000000101010100feffff7f"
    ), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9eec, "5b6fb58e61fa4759", bytes.fromhex(
        "2f0011020800000000000000bc53eb00089faa017cde7802bd0000000200000000000000030000000000000001000000"
        "00000000feffff7f00000000ab0c000000000000ac0c000000000000bb0500ff"
    ), 'ptr:fx_iq_disp_ptr'),
    (0x1aa9f58, "de47c9b27eb8d300", bytes.fromhex("ab0c000000000000ad0c000000000000ba0500ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9f88, "de47c9b27eb8d300", bytes.fromhex("ab0c000000000000ae0c000000000000b90500ff"), 'seg1 FX-secondary/menu code cave or table'),
    (0x1aa9fb8, "17b0761f87b081d5", bytes.fromhex("ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"), 'seg1 FX-secondary/menu code cave or table'),
]
