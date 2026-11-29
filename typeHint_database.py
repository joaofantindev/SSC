# são dicas de tipo
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class config:
    hos: str = "localhost"
    port: int = 5432
    tags: list[str] = field(default_factory=list)
    criado_em: datetime = field(default_factory=datetime.now)

cfg = config(hos="meu_host", port=5432, tags=["tag1", "tag2"])
print(cfg)

print(cfg == config(hos="meu_host", port=5432, tags=["tag1", "tag2"]))  # True

# pesquisa : field(default_factory=list)
# estuda esse codigo pra entender melhor
