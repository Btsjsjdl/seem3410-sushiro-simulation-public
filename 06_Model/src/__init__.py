"""SEEM3410 Sushiro Evening-Peak Discrete-Event Simulation Package.

Original project code authored for SEEM3410 Team Project under D-019/D-020 and
03_Sushiro_Development/CURRENT_MODEL_CONTRACT.md. Does not copy or modify
instructor-supplied TeachingCode files.
"""

from .schema import (
    Channel, CompositeSetSpec, EventPriority, PartyRecord, PartyStatus,
    ReplicationOutput, ResourceState, ResourceType, ResourceUnit, ScenarioConfig,
)
from .generators import build_layout_resources, generate_replication_inputs
from .policies import (
    find_contiguous_counter_runs, predict_resource_ready_time_observable,
    select_best_composite_set_observable, select_booth_index_from_sizes,
    select_party_for_booth,
)
from .simulator import SushiroSimulator, run_single_replication

__version__ = "2.0.0"
__all__ = [
    "Channel", "CompositeSetSpec", "EventPriority", "PartyRecord", "PartyStatus",
    "ReplicationOutput", "ResourceState", "ResourceType", "ResourceUnit",
    "ScenarioConfig", "build_layout_resources", "generate_replication_inputs",
    "find_contiguous_counter_runs", "predict_resource_ready_time_observable",
    "select_best_composite_set_observable", "select_booth_index_from_sizes",
    "select_party_for_booth", "SushiroSimulator", "run_single_replication",
]
