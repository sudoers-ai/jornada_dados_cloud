**Dica 2: o que está errado.** A política usa \`"Action": ["s3:*"]\`, ou seja,
tudo — inclusive \`s3:PutObject\` e \`s3:DeleteObject\`. Uma chave de leitura só
precisa de \`s3:GetObject\`, \`s3:ListBucket\` e \`s3:GetBucketLocation\`. E o
arquivo apagado tem uma cópia em \`.lixeira/\`.