from pydantic import BaseModel, Field
from typing import List, Optional

class Ingrediente(BaseModel):
    nome: str
    quantita: Optional[str] = "non specificata"
    scadenza_vicina: bool = False

class CucinaState(BaseModel):
    dispensa: List[Ingrediente] = Field(default_factory=list)
    allergie_intolleranze: List[str] = Field(default_factory=list)
    preferenze_gusto: List[str] = Field(default_factory=list)
    numero_persone: Optional[int] = Field(None)
    livello_abilita: Optional[str] = Field(None, description="Es: principiante, intermedio, esperto")
    note: Optional[str] = ""

