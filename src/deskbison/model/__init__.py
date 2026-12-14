from deskbison.model.heads import CausalLMOutput, ModelOutput
from deskbison.model.transformer import (
    DeskBisonBackbone,
    DeskBisonForCausalLM,
    DeskBisonModel,
    TokenEmbedding,
    build_model,
)

__all__ = [
    "DeskBisonForCausalLM",
    "DeskBisonModel",
    "DeskBisonBackbone",
    "TokenEmbedding",
    "build_model",
    "ModelOutput",
    "CausalLMOutput",
]


# Retain the old public factory and type names for existing callers.
NanoforgeModel = DeskBisonModel
NanoforgeBackbone = DeskBisonBackbone
NanoforgeForCausalLM = DeskBisonForCausalLM
