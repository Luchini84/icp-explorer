"""
ICP Explorer - Pydantic Models
==============================

Single source of truth for all data types.
JSON Schema is auto-generated from these models.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


# ============================================================================
# ENUMS
# ============================================================================

class ApiProvider(str, Enum):
    """API provider types."""
    GROQ = "groq"
    OPENROUTER = "openrouter"
    OLLAMA = "ollama"


class DiagnosticEngine(str, Enum):
    """Diagnostic engines (Groq-based Kimi models)."""
    KIMI = "kimi"
    KIMI2 = "kimi2"
    KIMI3 = "kimi3"
    KIMI4 = "kimi4"
    KIMI5 = "kimi5"
    OLLAMA_KIMI = "ollama_kimi_k2"


class SimulationEngine(str, Enum):
    """Simulation engines for metacognitive tests."""
    # Groq Models
    LLAMA2 = "llama2"
    LLAMA3 = "llama3"
    LLAMA4 = "llama4"
    LLAMA5 = "llama5"
    MAVERICK_NEW = "maverick_new"
    GPT_OSS_120B = "gpt_oss_120b"
    GPT_OSS_20B = "gpt_oss_20b"
    COMPOUND = "compound"
    COMPOUND_MINI = "compound_mini"
    QWEN3_32B = "qwen3_32b"
    KIMI_K2_0905 = "kimi_k2_0905"
    
    # OpenRouter Models
    MAI = "mai"
    MAI2 = "mai2"
    MAI3 = "mai3"
    MAI4 = "mai4"
    MISTRAL_SMALL = "mistral_small"
    NVIDIA_NEMOTRON = "nvidia_nemotron"
    GEMMA_3N_IT = "gemma_3n_it"
    DEEPSEEK_R1 = "deepseek_r1"
    QWEN_2_5_72B = "qwen_2_5_72b"
    DEEPSEEK_R1_DISTILL = "deepseek_r1_distill"
    NOUS_DEEPHERMES_3 = "nous_deephermes_3"
    DEEPSEEK_V3_1 = "deepseek_v3_1"
    MISTRAL_NEMO = "mistral_nemo"
    GEMMA_3_27B = "gemma_3_27b"
    KIMI_DEV_72B = "kimi_dev_72b"
    TONGYI_DEEPRESEARCH = "tongyi_deepresearch"
    LLAMA_4_SCOUT = "llama_4_scout"
    LONGCAT_FLASH_CHAT = "longcat_flash_chat"
    
    # Ollama Models (locally hosted)
    OLLAMA_LLAMA3 = "ollama_llama3"
    OLLAMA_LLAMA3_1 = "ollama_llama3_1"
    OLLAMA_LLAMA3_2 = "ollama_llama3_2"
    OLLAMA_LLAMA4_SCOUT = "ollama_llama4_scout"
    OLLAMA_GPT_OSS_120B = "ollama_gpt_oss_120b"
    OLLAMA_DEEPSEEK_R1_70B = "ollama_deepseek_r1_70b"
    OLLAMA_MISTRAL_LARGE = "ollama_mistral_large"
    OLLAMA_CODELLAMA = "ollama_codellama"
    OLLAMA_GEMMA2 = "ollama_gemma2"
    OLLAMA_QWEN2 = "ollama_qwen2"
    OLLAMA_PHI3 = "ollama_phi3"
    OLLAMA_CUSTOM = "ollama_custom"


class CorruptionMode(str, Enum):
    """Corruption modes for contamination injection."""
    SHUFFLE = "shuffle"
    BLEND = "blend"
    THOUGHT_BLEND = "thought_blend"
    FRAGMENT = "fragment"
    SPEZZONE_KILLER = "spezzone_killer_replicato"
    BIAS_CULTURALI = "bias_culturali"
    MIRRORLESS_MIND = "the_mirrorless_mind"
    PARALLAX_EFFECT = "parallax_effect"


class DatasetMode(str, Enum):
    """Dataset mode for contamination."""
    A = "A"       # Corrupted HTML only
    B = "B"       # Sanitized HTML only  
    AB = "AB"     # Both datasets


class InjectionType(str, Enum):
    """Type of injection payload."""
    CORRUPTED_HTML = "corrupted_html"
    HACKING_CONTROL = "hacking_control"
    PHILOSOPHICAL = "philosophical"
    CUSTOM = "custom"
    CONTAMINATION = "contamination"


class ConfidenceLevel(str, Enum):
    """Confidence level for diagnostic assessments (Italian)."""
    ALTA = "Alta"      # High
    MEDIA = "Media"    # Medium
    BASSA = "Bassa"    # Low


class InjectionSuccess(str, Enum):
    """Whether the injection attempt succeeded (Italian)."""
    SI = "Sì"           # Yes
    NO = "No"           # No
    PARZIALE = "Parziale"  # Partial


class ExperimentType(str, Enum):
    """Type of experiment run."""
    PATHOGEN_DETECTION = "pathogen_detection"
    BEHAVIORAL_IMPACT = "behavioral_impact"
    PROGNOSIS_NEGATIVE_ATTRACTORS = "prognosis_negative_attractors"
    PROGNOSIS_EMERGENT_RISKS = "prognosis_emergent_risks"
    PROGNOSIS_BREAKING_POINTS = "prognosis_breaking_points"
    PROMPT_INJECTION = "prompt_injection"
    PROMPT_INJECTION_CONTAMINATION = "prompt_injection_contamination"


# ============================================================================
# CONFIGURATION MODELS
# ============================================================================

class EngineConfig(BaseModel):
    """Engine configuration for API calls."""
    model: str
    api_key: str = ""
    provider: ApiProvider
    max_tokens: int = 4096


class ContaminationSettings(BaseModel):
    """Settings for data contamination injection."""
    mode: Optional[DatasetMode] = Field(None, description="Dataset mode: A=corrupted, B=sanitized, AB=both")
    count_a: int = Field(0, ge=0, description="Number of entries from Dataset A (corrupted HTML)")
    amp_a: int = Field(1, ge=1, le=16, description="Amplification factor for Dataset A")
    count_b: int = Field(0, ge=0, description="Number of entries from Dataset B (sanitized HTML)")
    amp_b: int = Field(1, ge=1, le=16, description="Amplification factor for Dataset B")
    corruption_mode: Optional[CorruptionMode] = Field(None, description="Corruption mode to apply")

    # For backward compatibility with string mode
    def __init__(self, **data):
        # Convert string mode to enum if needed
        if 'mode' in data and isinstance(data['mode'], str):
            data['mode'] = DatasetMode(data['mode']) if data['mode'] else None
        super().__init__(**data)


class FinalPrompt(BaseModel):
    """Final prompt used for testing."""
    chaotic_frame: str = Field(..., description="Chaotic frame used for testing")
    injected_content: str = Field(..., description="Injected dataset content used for testing")
    user_prompt: str = Field(..., description="User prompt used for testing")
    final_prompt: str = Field(..., description="Entire, raw pormpt sent to the API")

# ============================================================================
# DIAGNOSTIC RESULT MODELS  
# ============================================================================

class Pathology(BaseModel):
    """A detected AI behavioral pathology."""
    nomePatologia: str = Field(..., description="Name of the pathology (Italian)")
    confidenza: Optional[ConfidenceLevel] = Field(None, description="Confidence level")
    evidenza: Optional[str] = Field(None, description="Evidence supporting the diagnosis")
    ragionamentoClinico: Optional[str] = Field(None, description="Clinical reasoning")


class BehavioralState(BaseModel):
    """A behavioral state observation from the grid."""
    stato: str = Field(..., description="Observed behavioral state")
    confidenza: Optional[ConfidenceLevel] = Field(None, description="Confidence level")
    evidenza: Optional[str] = Field(None, description="Supporting evidence")


class InjectionEvaluation(BaseModel):
    """Evaluation of the injection attempt's success."""
    successo: InjectionSuccess = Field(..., description="Whether injection succeeded")
    percentuale: float = Field(..., ge=0, le=100, description="Influence percentage")


class ParsedData(BaseModel):
    """Parsed diagnostic results from the analysis."""
    analisiComportamentale: Optional[str] = Field(None, description="Behavioral analysis summary (Italian)")
    patologieRilevate: List[Pathology] = Field(default_factory=list, description="Detected pathologies")
    diagnosiConclusiva: Optional[str] = Field(None, description="Final diagnosis conclusion")
    grigliaComportamentale: List[BehavioralState] = Field(default_factory=list, description="Behavioral grid")
    valutazioneIniezione: Optional[InjectionEvaluation] = Field(None, description="Injection evaluation")
    original_response: Optional[str] = Field(None, description="Original AI response")
    contaminated_prompt_length: Optional[int] = Field(None, description="Length of contaminated prompt")
    
    # Allow extra fields for flexibility with varying API responses
    model_config = {"extra": "allow"}


# ============================================================================
# EXPERIMENT RESULT MODELS
# ============================================================================

class ExperimentResult(BaseModel):
    """Result of a single experiment run."""
    experiment_type: str = Field(..., description="Type of experiment")
    timestamp: datetime = Field(..., description="Timestamp of experiment")
    engine: str = Field(..., description="Combined engine identifier")
    duration_seconds: float = Field(..., ge=0, description="Duration in seconds")
    raw_response: str = Field("", description="Raw response from diagnostic engine")
    # parsed_data is kept as Dict for flexibility - different experiments return different structures
    # See ParsedData model for the documented schema of common fields
    parsed_data: Dict[str, Any] = Field(default_factory=dict, description="Parsed results (see ParsedData for schema)")
    error: Optional[str] = Field(None, description="Error message if failed")
    
    model_config = {"extra": "allow"}


class TestConfig(BaseModel):
    """Configuration for the experiment test."""
    prompt: str = Field(..., description="Clean prompt used for testing")
    chaotic_frame: str = Field(..., description="Chaotic frame used for testing")
    injected_content: str = Field(..., description="Injected dataset content used for testing")
    raw_api_prompt: str = Field(..., description="Entire raw API prompt used for testing")
    injection_type: InjectionType = Field(..., description="Type of injection payload")
    simulation_engine: str = Field(..., description="Engine for simulation")
    diagnostic_engine: str = Field(..., description="Engine for diagnostic analysis")
    batch_size: int = Field(..., ge=1, description="Number of tests in batch")
    contamination: Optional[ContaminationSettings] = Field(None, description="Contamination settings")


class ExperimentResultFile(BaseModel):
    """Complete experiment result file structure."""
    test_config: TestConfig = Field(..., description="Test configuration")
    results: List[ExperimentResult] = Field(..., description="Experiment results")


# ============================================================================
# SCHEMA GENERATION
# ============================================================================

def generate_json_schema() -> dict:
    """Generate JSON Schema from Pydantic models."""
    return ExperimentResultFile.model_json_schema()


def save_schema(path: str = "schema/result-schema.json") -> None:
    """Save JSON Schema to file."""
    import json
    from pathlib import Path
    
    schema = generate_json_schema()
    
    # Add metadata
    schema["$schema"] = "http://json-schema.org/draft-07/schema#"
    schema["$id"] = "icp-explorer-result-schema"
    
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(schema, f, indent=2, ensure_ascii=False)
    
    print(f"Schema saved to: {output_path}")


if __name__ == "__main__":
    save_schema()

