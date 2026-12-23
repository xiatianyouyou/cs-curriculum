# Day03 Sequential Logic / 时序逻辑
- DFF is the only stateful primitive: out(t)=in(t-1). Bit=Mux(out,in,load)->DFF; Register16=16 Bits; RAM tree: address MSB picks half, load gated to selected half, clock ticks everywhere; RAM8/64/512/4K/16K same recursion.
- DFF是唯一有状态原语，输出慢一拍；Bit用Mux在保持/写入间选；寄存器16个Bit并排；RAM靠地址最高位选半边、load只放行选中半边，时钟全局走。
- PC priority reset>load>inc>hold, 16-bit wraparound. Write takes effect next tick: reading during the write tick returns the old value.
- PC优先级复位>装载>自增>保持，16位回绕；写入下一拍才生效，写的那拍读到旧值。
