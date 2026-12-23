# Problems Day03 时序逻辑 Sequential Logic
1. DFF one-tick delay; Bit load/hold; Register16 write returns old value, hold, overwrite.
2. RAM8 full write/readback/isolation; RAM64 vs dict model 500 random ops; RAM512 boundaries; load=0 is a no-op everywhere; RAM4K address decode sample.
3. PC priority reset>load>inc>hold; wraparound 0xFFFF+1=0; counter sequence across wrap. Evidence: sequential.py 19/19.
