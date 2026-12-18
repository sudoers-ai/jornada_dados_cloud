**Dica 3: como resolver.** Tire o segredo do lake. Ou remova o objeto
(`make mc args="rm local/liga-lake/config/app_prod.env"`), ou suba uma versão do
arquivo **sem** a senha em texto puro (deixando só uma referência ao gerenciador
de segredos). Depois: `make conferir c=p2`.
