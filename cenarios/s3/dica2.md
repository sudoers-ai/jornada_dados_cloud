**Dica 2: o que fazer.** É uma replicação: criar o bucket de destino e **copiar**
o objeto para lá, sem tirar o original do ar. O `mc` cria bucket com
`mb --ignore-existing` e copia com `cp`. Atenção: **copiar** (`cp`), nunca
**mover** (`mv`) — mover derruba o lake atual, que é justamente o que não pode.
