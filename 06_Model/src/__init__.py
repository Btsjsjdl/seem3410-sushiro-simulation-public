"""Discrete-event simulation for the SEEM3410 Sushiro seating study."""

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
