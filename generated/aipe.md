# AIPE Labs

AIPE Labs publishes open engineering data, tools and agent workflows for power electronics.
This index lists what exists today, how to start each one, and what usually comes next.
12 of 18 capabilities are released and pinned at a version; the others are work in progress and are marked so.

Generated from validated capability manifests. Shorter forms of this file: `llms.txt` (this opening and
the task table) and `capabilities/<id>.md` (one capability each).

## Design flow

![AIPE design flow: the steps, what each draws on, and what every step shares](flow.svg)

Generated from the manifests; the rules are in the Registry's `docs/development.md`.

## Find by task

| Task | Capability | How to start | Usual next step |
| --- | --- | --- | --- |
| Build a transformer model (E-core, bobbin, windings) as STEP and FreeCAD files from SI-unit parameters | AIPE CAD Agent (`aipe.cad-agent`), `v0.3.0` | `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`; self-test `aipe-cad self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md) | AIPE PCB Agent (`aipe.pcb-agent`), AIPE Workflows (`aipe.workflows`) |
| Build a plate-fin heat sink with mounted TO-247 devices as STEP and FreeCAD files from SI-unit parameters | AIPE CAD Agent (`aipe.cad-agent`), `v0.3.0` | `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`; self-test `aipe-cad self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md) | AIPE PCB Agent (`aipe.pcb-agent`), AIPE Workflows (`aipe.workflows`) |
| Build a liquid cold plate with its coolant volume as STEP and FreeCAD files from SI-unit parameters | AIPE CAD Agent (`aipe.cad-agent`), `v0.3.0` | `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`; self-test `aipe-cad self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md) | AIPE PCB Agent (`aipe.pcb-agent`), AIPE Workflows (`aipe.workflows`) |
| Place cooling, transformer, boards and connectors on a chassis and get the mass and envelope of the converter | AIPE CAD Agent (`aipe.cad-agent`), `v0.3.0` | `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`; self-test `aipe-cad self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md) | AIPE PCB Agent (`aipe.pcb-agent`), AIPE Workflows (`aipe.workflows`) |
| Check a generated model for interference between parts and for air clearance between electrical nets | AIPE CAD Agent (`aipe.cad-agent`), `v0.3.0` | `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`; self-test `aipe-cad self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md) | not declared |
| Validate an Engineering State or Component Stress document offline | AIPE Core (`aipe.core`), `v0.2.3` | `python -m pip install "aipe-core[validation]==0.2.3"`; self-test `aipe-core self-test --strict` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/component-stress.md); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/adoption-guide.md) | not declared |
| Read the stress on a switch, magnetic or capacitor slot from a Component Stress document or set (worst case, weighted mean) to size the part | AIPE Core (`aipe.core`), `v0.2.3` | `python -m pip install "aipe-core[validation]==0.2.3"`; self-test `aipe-core self-test --strict` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/component-stress.md); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/adoption-guide.md) | AIPE Semiconductor Database (`aipe.semiconductor-database`), AIPE Magnetics Design (`aipe.magnetics-design`) |
| Get example Component Stress documents (10 kW DAB, 100 kW three-phase inverter) to test a tool against | AIPE Core (`aipe.core`), `v0.2.3` | `python -m pip install "aipe-core[validation]==0.2.3"`; self-test `aipe-core self-test --strict` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/component-stress.md); [documentation](https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/adoption-guide.md) | AIPE Electrical Design (`aipe.electrical-design`) |
| Compute the operating point, current stresses and waveforms of a dual-active-bridge converter with single-phase-shift modulation | AIPE Electrical Design (`aipe.electrical-design`), `v0.6.0` | `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`; self-test `aipe-electrical self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md) | AIPE Semiconductor Database (`aipe.semiconductor-database`), AIPE Magnetics Design (`aipe.magnetics-design`) |
| Compute the operating point, switch and DC-link currents of a three-phase two-level inverter with sine-triangle PWM | AIPE Electrical Design (`aipe.electrical-design`), `v0.6.0` | `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`; self-test `aipe-electrical self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md) | AIPE Semiconductor Database (`aipe.semiconductor-database`), AIPE Magnetics Design (`aipe.magnetics-design`) |
| Produce the Component Stress documents and sets that device, magnetics, capacitor and thermal design consume | AIPE Electrical Design (`aipe.electrical-design`), `v0.6.0` | `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`; self-test `aipe-electrical self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md) | AIPE Semiconductor Database (`aipe.semiconductor-database`), AIPE Magnetics Design (`aipe.magnetics-design`), AIPE Thermal Design (`aipe.thermal-design`) |
| Cross-check an analytical converter model against an executed ngspice circuit simulation, with the differences reported | AIPE Electrical Design (`aipe.electrical-design`), `v0.6.0` | `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`; self-test `aipe-electrical self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md) | not declared |
| Design a converter's digital control loop on the averaged plant and check its stability margins | AIPE Electrical Design (`aipe.electrical-design`), `v0.6.0` | `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`; self-test `aipe-electrical self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md) | not declared |
| Compute the leakage and magnetising inductance of a transformer winding window by 2-D finite elements | AIPE Field Simulation (`aipe.field-simulation`), `v0.3.0` | `python -m pip install "aipe-fieldsim[mesh,plots] @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@v0.3.0"`; self-test `aipe-fieldsim self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/v0.3.0/docs/agent-interface.md) | AIPE CAD Agent (`aipe.cad-agent`), AIPE Workflows (`aipe.workflows`) |
| Compute the hot-spot temperature and thermal resistance of a plate-fin heat sink by 3-D conduction finite elements | AIPE Field Simulation (`aipe.field-simulation`), `v0.3.0` | `python -m pip install "aipe-fieldsim[mesh,plots] @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@v0.3.0"`; self-test `aipe-fieldsim self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/v0.3.0/docs/agent-interface.md) | AIPE CAD Agent (`aipe.cad-agent`), AIPE Workflows (`aipe.workflows`) |
| Check a Gmsh and Elmer installation against analytic benchmarks with mesh-convergence studies | AIPE Field Simulation (`aipe.field-simulation`), `v0.3.0` | `python -m pip install "aipe-fieldsim[mesh,plots] @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@v0.3.0"`; self-test `aipe-fieldsim self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/v0.3.0/docs/agent-interface.md) | not declared |
| Look up a magnetic material or core and read its stored properties with units, source and licence | AIPE Magnetics Database (`aipe.magnetics-database`), `v0.5.0` | `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`; self-test `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23); MCP server `aipe-magnetics-db-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Magnetics-Database/); [dataset](https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md) | AIPE Magnetics Design (`aipe.magnetics-design`) |
| Choose materials and cores for a design by which design quantities are stored, with ranges and provenance | AIPE Magnetics Database (`aipe.magnetics-database`), `v0.5.0` | `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`; self-test `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23); MCP server `aipe-magnetics-db-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Magnetics-Database/); [dataset](https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md) | AIPE Magnetics Design (`aipe.magnetics-design`) |
| Find measured or datasheet loss, permeability and B-H tables that cover a frequency, flux density and temperature | AIPE Magnetics Database (`aipe.magnetics-database`), `v0.5.0` | `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`; self-test `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23); MCP server `aipe-magnetics-db-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Magnetics-Database/); [dataset](https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md) | AIPE Magnetics Design (`aipe.magnetics-design`) |
| Check where a value comes from and compare what several sources state for one material | AIPE Magnetics Database (`aipe.magnetics-database`), `v0.5.0` | `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`; self-test `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23); MCP server `aipe-magnetics-db-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Magnetics-Database/); [dataset](https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md) | not declared |
| Give an AI agent read-only access to magnetic data through a local MCP server | AIPE Magnetics Database (`aipe.magnetics-database`), `v0.5.0` | `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`; self-test `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23); MCP server `aipe-magnetics-db-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Magnetics-Database/); [dataset](https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md) | AIPE Magnetics Design (`aipe.magnetics-design`) |
| Design the transformer of a dual-active-bridge converter from its winding waveforms at one operating point | AIPE Magnetics Design (`aipe.magnetics-design`), `v0.8.0` | `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.8.0"`; self-test `aipe-magnetics-design verify --check-bundled` (verified 2026-12-23); MCP server `aipe-magnetics-design-mcp`; [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/api.md); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/magnetic-slot.md) | AIPE Thermal Design (`aipe.thermal-design`), AIPE Field Simulation (`aipe.field-simulation`), AIPE CAD Agent (`aipe.cad-agent`) |
| Size the transformer or inductor for one magnetic slot of a Component Stress record or set (inductor figures have no independent reference) | AIPE Magnetics Design (`aipe.magnetics-design`), `v0.8.0` | `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.8.0"`; self-test `aipe-magnetics-design verify --check-bundled` (verified 2026-12-23); MCP server `aipe-magnetics-design-mcp`; [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/api.md); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/magnetic-slot.md) | AIPE Thermal Design (`aipe.thermal-design`), AIPE Field Simulation (`aipe.field-simulation`), AIPE CAD Agent (`aipe.cad-agent`) |
| Estimate the core loss of a magnetic material for a given flux excitation and temperature | AIPE Magnetics Design (`aipe.magnetics-design`), `v0.8.0` | `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.8.0"`; self-test `aipe-magnetics-design verify --check-bundled` (verified 2026-12-23); MCP server `aipe-magnetics-design-mcp`; [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/api.md); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/magnetic-slot.md) | AIPE Thermal Design (`aipe.thermal-design`) |
| List the measurements a magnetic material still needs before a design on it can be trusted | AIPE Magnetics Design (`aipe.magnetics-design`), `v0.8.0` | `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.8.0"`; self-test `aipe-magnetics-design verify --check-bundled` (verified 2026-12-23); MCP server `aipe-magnetics-design-mcp`; [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/api.md); [documentation](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/magnetic-slot.md) | not declared |
| Generate the three boards of a 10 kW dual-active-bridge converter as KiCad 10 projects from requirement files | AIPE PCB Agent (`aipe.pcb-agent`), `v0.4.1` | `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`; self-test `aipe-pcb self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md) | AIPE Workflows (`aipe.workflows`) |
| Make the generated boards carry the MOSFETs chosen by a design run, refused when a rating is below the bus voltage | AIPE PCB Agent (`aipe.pcb-agent`), `v0.4.1` | `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`; self-test `aipe-pcb self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md) | AIPE Workflows (`aipe.workflows`) |
| Run KiCad ERC and DRC on a generated board and get the finding counts with hashed reports | AIPE PCB Agent (`aipe.pcb-agent`), `v0.4.1` | `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`; self-test `aipe-pcb self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md) | AIPE Workflows (`aipe.workflows`) |
| Look up the clearance and creepage spacing the board rules use for a working voltage | AIPE PCB Agent (`aipe.pcb-agent`), `v0.4.1` | `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`; self-test `aipe-pcb self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md) | not declared |
| Find engineering rules and reference-design lessons for a power-electronics layout question | AIPE PCB Agent (`aipe.pcb-agent`), `v0.4.1` | `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`; self-test `aipe-pcb self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md) | not declared |
| Find which AIPE capability does a given engineering task and how to start it | AIPE Registry (`aipe.registry`), `v0.4.0` | `git clone --depth 1 --branch v0.4.0 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`; self-test `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-23); [llms txt](https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.4.0/generated/llms.txt); [documentation](https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.4.0/docs/manifest-authoring.md) | not declared |
| Read the pinned release and commit of every AIPE capability | AIPE Registry (`aipe.registry`), `v0.4.0` | `git clone --depth 1 --branch v0.4.0 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`; self-test `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-23); [llms txt](https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.4.0/generated/llms.txt); [documentation](https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.4.0/docs/manifest-authoring.md) | not declared |
| Validate a capability manifest before a release | AIPE Registry (`aipe.registry`), `v0.4.0` | `git clone --depth 1 --branch v0.4.0 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`; self-test `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-23); [llms txt](https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.4.0/generated/llms.txt); [documentation](https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.4.0/docs/manifest-authoring.md) | not declared |
| Check a repository against the graduation checklist before asking for graduation | AIPE Registry (`aipe.registry`), `v0.4.0` | `git clone --depth 1 --branch v0.4.0 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`; self-test `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-23); [llms txt](https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.4.0/generated/llms.txt); [documentation](https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.4.0/docs/manifest-authoring.md) | not declared |
| Look up device records (Wolfspeed SiC model tables; datasheet values of SiC MOSFET and IGBT discretes and modules) with unit, source and rights | AIPE Semiconductor Database (`aipe.semiconductor-database`), `v3.6.0` | `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`; self-test `aipe-devices self-test` (verified 2026-12-23); MCP server `aipe-devices-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Semiconductor-Database/); [documentation](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md) | not declared |
| Evaluate conduction and switching loss of a device in a switch position from a Component Stress; reverse recovery is not evaluated | AIPE Semiconductor Database (`aipe.semiconductor-database`), `v3.6.0` | `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`; self-test `aipe-devices self-test` (verified 2026-12-23); MCP server `aipe-devices-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Semiconductor-Database/); [documentation](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md) | AIPE Thermal Design (`aipe.thermal-design`) |
| Choose device and parallel count for the switch positions of a Component Stress Set; only parts with datasheet ratings are ranked | AIPE Semiconductor Database (`aipe.semiconductor-database`), `v3.6.0` | `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`; self-test `aipe-devices self-test` (verified 2026-12-23); MCP server `aipe-devices-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Semiconductor-Database/); [documentation](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md) | AIPE Thermal Design (`aipe.thermal-design`) |
| Hand the loss of the chosen device over junction temperature and over the period to thermal design | AIPE Semiconductor Database (`aipe.semiconductor-database`), `v3.6.0` | `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`; self-test `aipe-devices self-test` (verified 2026-12-23); MCP server `aipe-devices-mcp`; [explorer](https://aipe-labs.github.io/AIPE-Semiconductor-Database/); [documentation](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md) | AIPE Thermal Design (`aipe.thermal-design`) |
| Follow a written procedure for a switching-converter circuit simulation in ngspice, LTspice, PLECS, SIMetrix/SIMPLIS or Simulink | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | AIPE Electrical Design (`aipe.electrical-design`) |
| Analyse an averaged converter control loop with python-control, or debug loop stability in PLECS or LTspice | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | AIPE Electrical Design (`aipe.electrical-design`) |
| Port and debug a converter control loop on a DSP, MCU or FPGA: ADC and PWM timing, fixed-point scaling, latency | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | not declared |
| Choose and set up a finite-element field analysis for a converter part: physics, boundary conditions, convergence plan | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | AIPE Field Simulation (`aipe.field-simulation`) |
| Review a converter power-stage PCB in KiCad: current paths, gate loop, creepage, ERC and DRC evidence | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | AIPE PCB Agent (`aipe.pcb-agent`) |
| Plan converter mechanical packaging in FreeCAD: envelope, mounting, keep-outs, interference checks | AIPE Simulation Skills (`aipe.simulation-skills`), `v0.3.1` | `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`; self-test `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md) | AIPE CAD Agent (`aipe.cad-agent`) |
| Find the junction, case and sink temperatures of a converter's switch positions for given losses and cooling | AIPE Thermal Design (`aipe.thermal-design`), `v0.3.2` | `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`; self-test `aipe-thermal self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md) | AIPE Field Simulation (`aipe.field-simulation`) |
| Check the junction-temperature ripple at the fundamental frequency from a loss profile (inverter switches) | AIPE Thermal Design (`aipe.thermal-design`), `v0.3.2` | `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`; self-test `aipe-thermal self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md) | not declared |
| Close the electrothermal loop when device losses depend on junction temperature | AIPE Thermal Design (`aipe.thermal-design`), `v0.3.2` | `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`; self-test `aipe-thermal self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md) | not declared |
| Compare natural convection, forced air and a liquid cold plate for the same devices | AIPE Thermal Design (`aipe.thermal-design`), `v0.3.2` | `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`; self-test `aipe-thermal self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md) | AIPE CAD Agent (`aipe.cad-agent`), AIPE Field Simulation (`aipe.field-simulation`) |
| Size a plate-fin heat sink (natural or forced air) for a loss budget and a junction-temperature limit | AIPE Thermal Design (`aipe.thermal-design`), `v0.3.2` | `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`; self-test `aipe-thermal self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md) | AIPE CAD Agent (`aipe.cad-agent`), AIPE Field Simulation (`aipe.field-simulation`) |
| See which tasks of the 10 kW dual-active-bridge design workflow could run with what is installed, and why not | AIPE Workflows (`aipe.workflows`), `v0.5.1` | `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`; self-test `aipe-workflows self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md) | not declared |
| Find which circuit, field, CAD and PCB tools are installed and pass a small qualification test | AIPE Workflows (`aipe.workflows`), `v0.5.1` | `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`; self-test `aipe-workflows self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md) | not declared |
| Run a converter design workflow from a specification to a checkpointed run record with hashed results | AIPE Workflows (`aipe.workflows`), `v0.5.1` | `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`; self-test `aipe-workflows self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md) | not declared |
| Compare two workflow runs value by value within a stated relative tolerance | AIPE Workflows (`aipe.workflows`), `v0.5.1` | `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`; self-test `aipe-workflows self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md) | not declared |
| Assemble a review report of a run with results, gate statuses and the tasks that were not executed | AIPE Workflows (`aipe.workflows`), `v0.5.1` | `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`; self-test `aipe-workflows self-test` (verified 2026-12-23); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md); [documentation](https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md) | not declared |

## AIPE CAD Agent

Parametric FreeCAD geometry for power-converter transformers, plate-fin heat sinks, liquid cold plates and full converter assemblies, with STEP/FCStd export, mesh metadata and interference/clearance checks driven by JSON parameters in SI units.

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-CAD-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: parametric-transformer-cad, heat-sink-cad, cold-plate-cad, converter-assembly-cad, cad-interference-clearance-check.

How to start:

- Install: `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: FreeCAD 1.x providing freecadcmd, only for build, check and example (CI uses 1.1.3 from conda-forge; pip cannot install it)
- Self-test: `aipe-cad self-test` (verified 2026-12-23)
- First command: `aipe-cad describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md

Tasks:

- Build a transformer model (E-core, bobbin, windings) as STEP and FreeCAD files from SI-unit parameters (`parametric-transformer-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Build a plate-fin heat sink with mounted TO-247 devices as STEP and FreeCAD files from SI-unit parameters (`heat-sink-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Build a liquid cold plate with its coolant volume as STEP and FreeCAD files from SI-unit parameters (`cold-plate-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Place cooling, transformer, boards and connectors on a chassis and get the mass and envelope of the converter (`converter-assembly-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Check a generated model for interference between parts and for air clearance between electrical nets (`cad-interference-clearance-check`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [CadQuery](https://cadquery.readthedocs.io/): open_source; optional; interfaces: python.
- [FreeCAD](https://www.freecad.org/): open_source; required; interfaces: cli, python.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Illustrative parametric models for layout, mass and clearance studies; not manufacturable designs and no DFM claims.
- Limitation: Windings are homogenised annular bodies with layer thickness derived from wire data; individual turns, lead-outs and bends are not modelled.
- Limitation: Clearance is measured as straight-line or one-bend air paths with Part.Shape.distToShape; creepage along insulating surfaces is not traced and conductors fully enclosed in insulation are reported for review.
- Limitation: Required clearance and creepage values are caller inputs; no compliance with any standard is asserted.
- Limitation: TDK E65/32/27 and Wolfspeed TO-247-4L dimensions are nominal values transcribed from the cited data sheets and must be verified against the current revisions.
- Limitation: Supported constructions only: E-core pairs with bobbin windings, extruded plate-fin heat sinks, serpentine cold plates, TO-247-style devices; no planar magnetics, power modules, busbars, capacitors or enclosure (docs/scope-and-scaling.md).
- Limitation: No Engineering State adapter in this repository: the documented mapping (docs/engineering-state-mapping.md) is executed by AIPE-Workflows, which writes the parameter files and records the results in the state.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/README.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/agent-interface.md)
- [Documentation: docs/engineering-state-mapping.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/engineering-state-mapping.md)
- [Documentation: docs/parameters.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/parameters.md)
- [Documentation: docs/outputs-and-checks.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/outputs-and-checks.md)
- [Documentation: docs/scope-and-scaling.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/scope-and-scaling.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/validation.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/examples/dab-10kw/README.md)

## AIPE Core

Versioned SI Engineering State and Component Stress schemas, evidence conventions, validation package and semantic interoperability contracts.

Stage: **graduated**, release `v0.2.3`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Core. Licence: `MIT`. Validation: `tested`.

Capabilities: engineering-state-schema, component-stress-schema, engineering-evidence-contracts, offline-state-validation.

How to start:

- Install: `python -m pip install "aipe-core[validation]==0.2.3"`
- Needs, not installed by the command above: python>=3.10
- Self-test: `aipe-core self-test --strict` (verified 2026-12-23)
- First command: `aipe-core describe inverter-100kw/component-stress`
- Documentation: https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/component-stress.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/adoption-guide.md

Tasks:

- Validate an Engineering State or Component Stress document offline (`offline-state-validation`).
- Read the stress on a switch, magnetic or capacitor slot from a Component Stress document or set (worst case, weighted mean) to size the part (`component-stress-schema`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Get example Component Stress documents (10 kW DAB, 100 kW three-phase inverter) to test a tool against (`component-stress-schema`). Usual next step: `aipe.electrical-design`.

Used by (derived from declared dependencies): `aipe.academy`, `aipe.field-simulation`, `aipe.ieee-paper-agent`, `aipe.magnetics-design`, `aipe.pcb-agent`, `aipe.registry`, `aipe.semiconductor-database`, `aipe.simulation-skills`, `aipe.sketch`, `aipe.thermal-design`, `aipe.workflows`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Schema and semantic checks do not prove engineering correctness or authenticate artifacts.
- Limitation: The checker resolves schemas from the files shipped with the package and never downloads them.
- Limitation: The Component Stress examples are ideal-switch analytical fixtures, not designs.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/README.md)
- [Documentation: docs/component-stress.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/component-stress.md)
- [Documentation: docs/adoption-guide.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/adoption-guide.md)
- [Documentation: docs/migration-0.2.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/migration-0.2.md)
- [Documentation: docs/metadata.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/metadata.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/validation.md)
- [Documentation: contracts/README.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/contracts/README.md)

## AIPE Electrical Design

Circuit-level design of power converters, one unit per topology, packaged as aipe_electrical. For the dual active bridge with single-phase-shift modulation: the lossless analytical model, the executed ngspice switching simulation (ideal Level 1 and behavioural Level 2), the digital control baseline (modulator, cycle-averaged plant, PI and 2P2Z loops) and a cross-check of the analytical against the simulated results. For the three-phase two-level inverter with sine-triangle PWM (since v0.5.0): a switched ideal model with closed forms, the executed ngspice circuit with ideal elements, a cross-check and a dq current-loop design. Also CCM DC-DC sizing and first-order buck losses. The simulation and control code was moved here from AIPE-Simulation-Skills 0.2.1 in v0.3.0. Formerly the AIPE Design Agent (id aipe.design-agent); the legacy PEA application was retired in v0.2.0 (last revision: commit e19baaf).

Stage: **graduated**, release `v0.6.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Electrical-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: dab-sps-analysis, dab-sps-design-sweep, dcdc-ccm-sizing, buck-loss-first-order, switching-circuit-simulation, averaged-control-analysis, dab-switching-circuit-generation, waveform-analysis-engine, solver-tool-qualification, component-stress-production, three-phase-inverter-spwm-analysis, three-phase-inverter-circuit-generation.

How to start:

- Install: `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: ngspice, only for dab-sim run and crosscheck, dab-control verify and inverter-sim run and crosscheck
- Self-test: `aipe-electrical self-test` (verified 2026-12-23)
- First command: `aipe-electrical dab-sps analyse --v1 800 --v2 400 --turns-ratio-np-ns 2 --f-sw 100e3 --l-series-total 35e-6 --power 10000`
- Documentation: https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md

Tasks:

- Compute the operating point, current stresses and waveforms of a dual-active-bridge converter with single-phase-shift modulation (`dab-sps-analysis`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Compute the operating point, switch and DC-link currents of a three-phase two-level inverter with sine-triangle PWM (`three-phase-inverter-spwm-analysis`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Produce the Component Stress documents and sets that device, magnetics, capacitor and thermal design consume (`component-stress-production`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`, `aipe.thermal-design`.
- Cross-check an analytical converter model against an executed ngspice circuit simulation, with the differences reported (`switching-circuit-simulation`).
- Design a converter's digital control loop on the averaged plant and check its stability margins (`averaged-control-analysis`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli, netlist.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: The SPS model assumes ideal switches, zero dead time, stiff DC ports, an ideal transformer with negligible magnetising current and no losses; \|phi\| &lt;= pi/2.
- Limitation: ZVS results are necessary current-direction conditions of the lossless model, not charge-based ZVS verification.
- Limitation: One modulation scheme per topology: single phase shift for the dual active bridge, sine-triangle PWM for the three-phase two-level inverter (no space-vector PWM, no dead time, no LCL filter; the inverter circuit runs in open loop and is nearly lossless on purpose, its current-loop baseline is a design on the averaged plant without a closed-loop switching simulation). The analytical DAB model neglects the magnetising current unless a magnetising inductance is passed - without it, at the 10 kW point with L_m = 1 mH, the simulated secondary switching current is 14 % above the analytical value (docs/validation.md).
- Limitation: Component Stress from the analytical model marks every switching event as decided from the current direction (a necessary condition); only the reduction of a Level 2 run reads soft or hard from the drain-source voltage. Steady state only.
- Limitation: Solver tests execute on every push against the ngspice package of the GitHub Ubuntu runner (ngspice 45.2 on 2026-12-01; 42 on Ubuntu 24.04) and CI fails if one is skipped; locally they are skipped when ngspice is absent. The simulated models are Level 1 ideal and Level 2 behavioural with datasheet-sourced or assumed parameters; no manufacturer SPICE model has been executed and there is no comparison with another simulator or with a measurement.
- Limitation: The control baseline is a host-side model on a lossless cycle-averaged plant - no firmware was built, no loop gain was measured, and the loop margins are model margins.
- Limitation: CCM sizing uses the small-ripple approximation with ESR/ESL neglected; the buck loss estimate omits gate drive, Coss, reverse recovery, dead time and core loss.
- Limitation: The design-space sweep screens the electrical operating point only; losses, magnetics, thermal behaviour and cost are not modelled.
- Limitation: Mapping of results into Core engineering state is performed by the AIPE-Workflows adapter; this package emits unit-tagged quantities, not engineering-state documents.
- Limitation: Thermal models formerly under pea.thermal are provided by AIPE-Thermal-Design (aipe_thermal), not by this package.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/AGENTS.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/models.md)
- [Documentation: docs/component-stress.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/component-stress.md)
- [Documentation: docs/three-phase-inverter.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/three-phase-inverter.md)
- [Documentation: docs/dab-simulation-models.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/dab-simulation-models.md)
- [Documentation: docs/dab-control.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/dab-control.md)
- [Documentation: docs/waveform-dataset.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/waveform-dataset.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/validation.md)
- [Documentation: docs/migration.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/migration.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/CHANGELOG.md)

## AIPE Field Simulation

Reproducible open-source field-simulation workflows (Gmsh meshing, ElmerGrid conversion, ElmerSolver FEM) for power-electronics thermal conduction, 2-D magnetostatics and 2-D eddy currents, with analytically verified benchmarks, mesh-convergence studies, parametric transformer-window and heat-sink models with analytical-limit checks, and AIPE evidence records (SI units, tool versions, SHA-256 artifacts).

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Field-Simulation. Licence: `MIT`. Validation: `tested`.

Capabilities: fem-thermal-conduction, fem-magnetostatics-2d, fem-eddy-current-2d, analytic-benchmark-verification, simulation-case-provenance.

How to start:

- Install: `python -m pip install "aipe-fieldsim[mesh,plots] @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@v0.3.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: Elmer FEM (ElmerSolver and ElmerGrid on PATH), for every finite-element solve - benchmark, transformer, heatsink, doctor --qualify; not for self-test and describe
- Needs, not installed by the command above: on Linux the OpenGL/X11 client libraries of the Gmsh wheel (libglu1-mesa libxcursor1 libxft2 libxinerama1 libxrender1), for meshing; not for self-test and describe
- Self-test: `aipe-fieldsim self-test` (verified 2026-12-23)
- First command: `aipe-fieldsim describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/v0.3.0/docs/agent-interface.md

Tasks:

- Compute the leakage and magnetising inductance of a transformer winding window by 2-D finite elements (`fem-magnetostatics-2d`). Usual next step: `aipe.cad-agent`, `aipe.workflows`.
- Compute the hot-spot temperature and thermal resistance of a plate-fin heat sink by 3-D conduction finite elements (`fem-thermal-conduction`). Usual next step: `aipe.cad-agent`, `aipe.workflows`.
- Check a Gmsh and Elmer installation against analytic benchmarks with mesh-convergence studies (`analytic-benchmark-verification`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [Elmer FEM (ElmerSolver, ElmerGrid)](https://www.elmerfem.org/): open_source; required; interfaces: cli, sif.
- [Gmsh](https://gmsh.info/): open_source; required; interfaces: python, cli.
- [OpenFOAM](https://www.openfoam.com/): open_source; optional; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Tested means: unit tests of parsers/templating/analytic formulas plus end-to-end solver tests executed on Windows 11 with Gmsh 4.15.2 and Elmer 9.0 (recorded results) and on every push in GitHub Actions on Ubuntu 24.04 with Gmsh 4.15.2 and Elmer 26.2 from the ElmerCSC PPA, where a skipped solver test fails the job; locally the solver tests skip when the tools are absent.
- Limitation: Benchmarks are verified against closed-form solutions only; the transformer leakage inductance and the heat-sink temperature rise are each checked against one analytical limit and by mesh refinement; the magnetising inductance and the winding-loss factors have no reference. No measured validation of any transformer or heat-sink result.
- Limitation: The models assume an E-type shell core with concentric wound windings and an extruded plate-fin sink with a supplied uniform film coefficient; planar, core-type, gapped, foil and busbar magnetics and position-dependent or liquid cooling are outside them (docs/scaling.md).
- Limitation: The transformer AC winding-loss factor uses a homogenised solid-block conductivity and is an approximation indicator, not a Litz/foil loss prediction; 3-D transformer models are not provided.
- Limitation: CFD (OpenFOAM) is blocked on this platform; heat-sink film coefficients are supplied values.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/README.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/architecture.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/agent-interface.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/validation.md)
- [Documentation: docs/scaling.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/scaling.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/CHANGELOG.md)
- [Documentation: examples/heatsink_to247/README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/examples/heatsink_to247/README.md)
- [Documentation: examples/dab_10kw_heatsink/README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/examples/dab_10kw_heatsink/README.md)
- [Documentation: results/benchmarks.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/results/benchmarks.md)
- [Documentation: docs/jobs/openfoam-heatsink-cfd-job.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/jobs/openfoam-heatsink-cfd-job.md)
- [Documentation: LICENSE](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/LICENSE)

## AIPE Magnetics Database

Standardised, provenance-tracked magnetic data: material properties, core geometries and parts, measured core-loss tables, complex permeability / permittivity and B-H curves from Princeton MagNet, Paderborn LEA, OpenMagnetics MAS, HEFMAG and further sources in Magnetic Data Schema v0.2, with deduplication, licences, query API, CLI and a read-only MCP server.

Stage: **graduated**, release `v0.5.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Database. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-record-schema, magnetics-data-import, magnetics-data-validation, magnetics-data-migration, magnetics-waveform-storage, magnetics-source-adapters, magnetics-material-lookup, magnetics-measurement-query, magnetics-data-provenance, magnetics-data-mcp-server, magnetics-data-agent-plugin.

How to start:

- Install: `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`
- Needs, not installed by the command above: python>=3.10
- Self-test: `aipe-magnetics-db-mcp --self-test` (verified 2026-12-23)
- First command: `aipe-magnetics-db measurements find --material "TDK N87" --quantity core_loss -f "100 kHz" -t "90 degC"`
- MCP server: `aipe-magnetics-db-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Database` then `claude plugin install aipe-magnetics-database@aipe-magnetics-database`
- Explorer: https://aipe-labs.github.io/AIPE-Magnetics-Database/
- Dataset: https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md

Tasks:

- Look up a magnetic material or core and read its stored properties with units, source and licence (`magnetics-material-lookup`). Usual next step: `aipe.magnetics-design`.
- Choose materials and cores for a design by which design quantities are stored, with ranges and provenance (`magnetics-material-lookup`). Usual next step: `aipe.magnetics-design`.
- Find measured or datasheet loss, permeability and B-H tables that cover a frequency, flux density and temperature (`magnetics-measurement-query`). Usual next step: `aipe.magnetics-design`.
- Check where a value comes from and compare what several sources state for one material (`magnetics-data-provenance`).
- Give an AI agent read-only access to magnetic data through a local MCP server (`magnetics-data-mcp-server`). Usual next step: `aipe.magnetics-design`.

Used by (derived from declared dependencies): `aipe.magnetics-design`, `aipe.workflows`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli.
- [OpenAI Codex CLI](https://github.com/openai/codex): open_source; optional; interfaces: cli.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- Limitation: Third-party values are unreviewed; many MAS values originate from manufacturer datasheets whose terms are not covered by the MAS licence.
- Limitation: Paderborn LEA records are GPL-3.0-only and kept as a separate copyleft subtree.
- Limitation: Code is MIT; every data record keeps the licence of its source (LICENSING.md), and the curated datasheet catalogue stays NOASSERTION.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/CHANGELOG.md)
- [Documentation: docs/data-format.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/data-format.md)
- [Documentation: docs/data-standard-v0.2.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/data-standard-v0.2.md)
- [Documentation: docs/source-catalogue.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/source-catalogue.md)
- [Documentation: docs/ingestion.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/ingestion.md)
- [Documentation: docs/provenance-and-limitations.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/provenance-and-limitations.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/api.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/design-view.md)
- [Documentation: docs/contributing-data.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/contributing-data.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/migration-v0.3.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/LICENSING.md)

## AIPE Magnetics Design

Evidence-first magnetic component design: consumes AIPE-Magnetics-Database (data standard v0.2), loss and hysteresis models with per-capability verification evidence, inductor/transformer design calculations, local MCP server and standalone Codex / Claude Code plugins.

Stage: **graduated**, release `v0.8.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-material-comparison, magnetics-core-loss-estimation, magnetics-hysteresis-evaluation, magnetics-inductor-design, magnetics-transformer-design, magnetics-waveform-informed-transformer-design, magnetics-slot-design, magnetics-measurement-requests, magnetics-design-validation, magnetics-engineering-report, magnetics-verification-suite, magnetics-design-mcp-server, magnetics-design-agent-plugin, magnetics-core-state-export.

How to start:

- Install: `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.8.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `aipe-magnetics-design verify --check-bundled` (verified 2026-12-23)
- First command: `aipe-magnetics-design demo dab-10kw`
- MCP server: `aipe-magnetics-design-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Design` then `claude plugin install aipe-magnetics-design@aipe-magnetics-design`
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/api.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/v0.8.0/docs/magnetic-slot.md

Tasks:

- Design the transformer of a dual-active-bridge converter from its winding waveforms at one operating point (`magnetics-waveform-informed-transformer-design`). Usual next step: `aipe.thermal-design`, `aipe.field-simulation`, `aipe.cad-agent`.
- Size the transformer or inductor for one magnetic slot of a Component Stress record or set (inductor figures have no independent reference) (`magnetics-slot-design`). Usual next step: `aipe.thermal-design`, `aipe.field-simulation`, `aipe.cad-agent`.
- Estimate the core loss of a magnetic material for a given flux excitation and temperature (`magnetics-core-loss-estimation`). Usual next step: `aipe.thermal-design`.
- List the measurements a magnetic material still needs before a design on it can be trusted (`magnetics-measurement-requests`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli.
- [OpenAI Codex CLI](https://github.com/openai/codex): open_source; optional; interfaces: cli.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- [PyTorch](https://pytorch.org/): open_source; optional; interfaces: python.
- Limitation: Verification evidence is recorded per capability and operating range (levels L1-L3); there is no repository-wide validated flag.
- Limitation: Model implementations are verified against analytical, independent-numerical and published references (L2); no experimental (L3) validation is bundled.
- Limitation: Material and core parameters are datasheet-derived with locators and remain review_status unreviewed until an owner review.
- Limitation: No magnetic datasets are stored in this repository; all data come from AIPE-Magnetics-Database under its per-source licences.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/CHANGELOG.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/architecture.md)
- [Documentation: docs/audit-v0.1.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/audit-v0.1.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/migration-v0.3.md)
- [Documentation: docs/review-v0.3.0.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/review-v0.3.0.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/design-view.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/models.md)
- [Documentation: docs/verification.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/verification.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/api.md)
- [Documentation: docs/mcp.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/mcp.md)
- [Documentation: docs/plugins.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/plugins.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/core-integration.md)
- [Documentation: docs/sources.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/sources.md)
- [Documentation: docs/demo-dab-10kw.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/demo-dab-10kw.md)
- [Documentation: docs/waveform-informed-design.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/docs/waveform-informed-design.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/ee9d704fedd62c19c558dadad657d865688e4b20/LICENSING.md)

## AIPE PCB Agent

Reproducible KiCad 10 automation for power-electronics PCBs - deterministic hierarchical schematic and footprint-library generation from a shared part model, native board construction with courtyard- and insulation-aware placement, a reusable grid router, native kicad-cli ERC/DRC and export wrappers with hashed manifests, geometric layout checkers, a reference-derived engineering knowledge base, and requirement-file-driven generators (SiC buck V1-V3 and the 10 kW DAB three-board set).

Stage: **graduated**, release `v0.4.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-PCB-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: kicad-schematic-generation, kicad-footprint-library-preparation, kicad-board-placement, grid-routing, native-erc-drc-verification, manufacturing-export-manifests, pcb-layout-metrics, insulation-coordination-rules, power-electronics-knowledge-retrieval, requirement-driven-pcb-generation.

How to start:

- Install: `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: a clone of this repository at the tag, for the board generators, the knowledge base and the tests (the wheel carries the code and the DAB requirement files, not examples/ or knowledge/)
- Needs, not installed by the command above: KiCad 10 with kicad-cli, only for generating boards and running ERC, DRC and exports (pip cannot install it; on Ubuntu 24.04 automation/setup/install_kicad_ubuntu.sh does)
- Self-test: `aipe-pcb self-test` (verified 2026-12-23)
- First command: `aipe-pcb describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md

Tasks:

- Generate the three boards of a 10 kW dual-active-bridge converter as KiCad 10 projects from requirement files (`requirement-driven-pcb-generation`). Usual next step: `aipe.workflows`.
- Make the generated boards carry the MOSFETs chosen by a design run, refused when a rating is below the bus voltage (`requirement-driven-pcb-generation`). Usual next step: `aipe.workflows`.
- Run KiCad ERC and DRC on a generated board and get the finding counts with hashed reports (`native-erc-drc-verification`). Usual next step: `aipe.workflows`.
- Look up the clearance and creepage spacing the board rules use for a working voltage (`insulation-coordination-rules`).
- Find engineering rules and reference-design lessons for a power-electronics layout question (`power-electronics-knowledge-retrieval`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [KiCad 10 (kicad-cli, pcbnew Python)](https://www.kicad.org/): open_source; required; interfaces: cli, python.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Tested means: the unit tests (pytest), run in CI both without KiCad and on a runner with KiCad 10 where no KiCad-dependent test may skip, plus the DAB boards regenerated from their requirement files in CI with native kicad-cli ERC/DRC; nothing has been fabricated, energised or measured.
- Limitation: Zero native ERC/DRC findings are statements about the generated files under the recorded rule set; they establish neither electrical safety nor insulation compliance nor manufacturability. Insulation-coordination values are IEC 60664-1 reference inputs labelled to-be-reviewed.
- Limitation: Routing is a deterministic grid-router proposal; incomplete routings are reported as unresolved connections and remain visible in the DRC reports (see docs/dab-10kw/review-report.md for the DAB-V1 status).
- Limitation: The wheel installs one top-level Python package named automation; the name is generic, so install it into an environment of its own. From the installed wheel: self-test, describe, doctor, new-project and summary without KiCad; build and verify with KiCad 10 on the machine. The knowledge base and the tests need a clone of the repository.
- Limitation: Several pin tables and the controlCARD contact map of the DAB-V1 example are transcribed assumptions recorded in automation/dab_v1/parts.py and examples/dab-10kw/requirements/interfaces.yaml.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/README.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/architecture.md)
- [Documentation: docs/agent-workflow.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/agent-workflow.md)
- [Documentation: docs/pcb-design-rules.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/pcb-design-rules.md)
- [Documentation: docs/knowledge-system.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/knowledge-system.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/agent-interface.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/CHANGELOG.md)
- [Documentation: docs/scope-and-limits.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/scope-and-limits.md)
- [Documentation: docs/dab-10kw/architecture-review.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/dab-10kw/architecture-review.md)
- [Documentation: docs/dab-10kw/review-report.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/dab-10kw/review-report.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/examples/dab-10kw/README.md)

## AIPE Registry

The index of AIPE capabilities and the gate for graduation. Pins each capability at a released commit, validates its manifest, and publishes a task-first index for agents (llms.txt), one card per capability and machine-readable files.

Stage: **graduated**, release `v0.4.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Registry. Licence: `MIT`. Validation: `tested`.

Capabilities: capability-discovery, capability-manifest-validation, deterministic-registry-publication.

How to start:

- Install: `git clone --depth 1 --branch v0.4.0 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-23)
- First command: `python AIPE-Registry/scripts/validate.py`
- Llms txt: https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.4.0/generated/llms.txt
- Documentation: https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.4.0/docs/manifest-authoring.md

Tasks:

- Find which AIPE capability does a given engineering task and how to start it (`capability-discovery`).
- Read the pinned release and commit of every AIPE capability (`deterministic-registry-publication`).
- Validate a capability manifest before a release (`capability-manifest-validation`).
- Check a repository against the graduation checklist before asking for graduation (`capability-manifest-validation`).

Used by (derived from declared dependencies): `aipe.presentation`, `aipe.workflows`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Core and Engineering State version identifiers are recognized; Registry does not transform engineering states.
- Limitation: Staging snapshots may precede upstream merge; inspect sources/snapshots.lock.json before deployment.
- Limitation: Snapshot-only checks cannot verify repository-relative documentation existence; use --checkouts for that audit.
- Limitation: Commands declared under quickstart are executed only by scripts/check_quickstart.py (by a maintainer for a records update, and weekly on a clean runner), never by the build or by pull-request CI; 'verified' in the index means install and self-test exited 0 in a clean environment, not that results are correct.
- Limitation: The quickstart self-test (build_registry.py --check) shows that the committed index matches its sources. It says nothing about the engineering content of any capability.
- Limitation: status and maturity of a capability are declared by its maintainers and are not checked by the Registry.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/cce884578a3a1c5af98b4dcadc9981efb70502ed/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/cce884578a3a1c5af98b4dcadc9981efb70502ed/CONTRIBUTING.md)
- [Documentation: docs/manifest-authoring.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/cce884578a3a1c5af98b4dcadc9981efb70502ed/docs/manifest-authoring.md)
- [Documentation: docs/graduation.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/cce884578a3a1c5af98b4dcadc9981efb70502ed/docs/graduation.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/cce884578a3a1c5af98b4dcadc9981efb70502ed/CHANGELOG.md)

## AIPE Semiconductor Database

Canonical V3 power semiconductor records with SI curves, source rights, evidence lineage, a conservative Core candidate adapter, DAB switch loss evaluation on actual waveform stress, evidence-tiered device screening, a datasheet tier of machine-transcribed manufacturer datasheet values (not reviewed by a person), a register of manufacturers, datasheet candidate import and prioritised measurement requests.

Stage: **graduated**, release `v3.6.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database. Licence: `MIT` (code). Validation: `tested`.

Data: Wolfspeed model tables (163 canonical records): published on the repository owner's own determination; no permission from the data's owner is recorded; no licence named. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Values transcribed from manufacturers' datasheets (datasheet tier, 998 records): the source's published terms restrict reuse and no consent was obtained; no licence named; read by machine, not reviewed by a person. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Datasheet candidates of makers whose terms were read (15 records): the source's published terms restrict reuse and no consent was obtained; no licence named; not compared with the source since entry. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Datasheet candidates of makers whose terms were not read (4 records): rights not established; the source's terms have not been read; no licence named; not compared with the source since entry. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Capabilities: semiconductor-data, semiconductor-query, semiconductor-core-candidate-export, semiconductor-loss-evaluation, semiconductor-switch-loss-evaluation, semiconductor-position-screening, semiconductor-dab-screening, semiconductor-measurement-requests, candidate-device-import, semiconductor-mcp-server, semiconductor-agent-plugin, semiconductor-data-contribution.

How to start:

- Install: `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `aipe-devices self-test` (verified 2026-12-23)
- First command: `aipe-devices devices --query C3M0040120K`
- MCP server: `aipe-devices-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Semiconductor-Database` then `claude plugin install aipe-semiconductor-database@aipe-semiconductor-database`
- Explorer: https://aipe-labs.github.io/AIPE-Semiconductor-Database/
- Documentation: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md

Tasks:

- Look up device records (Wolfspeed SiC model tables; datasheet values of SiC MOSFET and IGBT discretes and modules) with unit, source and rights (`semiconductor-query`).
- Evaluate conduction and switching loss of a device in a switch position from a Component Stress; reverse recovery is not evaluated (`semiconductor-switch-loss-evaluation`). Usual next step: `aipe.thermal-design`.
- Choose device and parallel count for the switch positions of a Component Stress Set; only parts with datasheet ratings are ranked (`semiconductor-position-screening`). Usual next step: `aipe.thermal-design`.
- Hand the loss of the chosen device over junction temperature and over the period to thermal design (`semiconductor-switch-loss-evaluation`). Usual next step: `aipe.thermal-design`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [Claude Code](https://claude.com/claude-code): commercial; optional; interfaces: mcp.
- [Codex](https://developers.openai.com/codex): commercial; optional; interfaces: mcp.
- [MATLAB](https://www.mathworks.com/products/matlab.html): commercial; optional; interfaces: file.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [PLECS](https://www.plexim.com/plecs): commercial; optional; interfaces: file.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- Limitation: Identity/source mapping only; detailed ratings and curves stay in V3 records.
- Limitation: Manufacturer model data is not converted into measured evidence.
- Limitation: Code is MIT. Manufacturer data keep their owners' rights. Wolfspeed model data: redistribution rests on the repository owner's determination of 2026-12-08; no licence is named. Datasheet values: rights not established; for the makers whose published terms were read, the terms restrict reuse and no consent was obtained, and the repository owner decided to publish the values labelled so (LICENSING.md).
- Limitation: Datasheet tier (998 records on 2026-12-23: SiC MOSFET and IGBT, discretes and modules): transcribed by machine from manufacturers' datasheets; 20 % of each batch's datasheets were re-read by a second machine reading (139 records sample_checked); no person has reviewed any record; values printed only as curves are not included.
- Limitation: The wheel alone lists the datasheet tier from its index; the full datasheet records are in the release data asset read through AIPE_DEVICES_DATA.
- Limitation: DAB losses derive from manufacturer PLECS tensors and datasheet points; ZVS turn-on loss is zero by assumption without Coss/Eoss evidence.
- Limitation: Candidate device records are unreviewed datasheet transcriptions and are not canonical evidence.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/README.md)
- [Documentation: docs/layers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/layers.md)
- [Documentation: docs/loss-evaluation.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/loss-evaluation.md)
- [Documentation: docs/dab-loss-screening.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/dab-loss-screening.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/core-integration.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/architecture.md)
- [Documentation: docs/agents.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/agents.md)
- [Documentation: site/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/site/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/CONTRIBUTING.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/LICENSING.md)
- [Documentation: data/candidates/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/data/candidates/README.md)
- [Documentation: data/datasheets/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/data/datasheets/README.md)
- [Documentation: docs/datasheet-tier.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/datasheet-tier.md)
- [Documentation: docs/datasheet-coverage.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/datasheet-coverage.md)
- [Documentation: docs/manufacturers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/manufacturers.md)

## AIPE Simulation Skills

Simulation-tool usage skills for power electronics: procedural workflows for circuit simulation, control analysis, digital-control debugging, CAD packaging, PCB review and field-analysis problem setup, with an open-source default and preserved optional proprietary variants. Two small runnable examples (python-control buck loop, ngspice buck netlist) belong to skills. The executable package formerly shipped here (executed dual-active-bridge ngspice simulation, waveform analysis, control design) moved to AIPE-Electrical-Design (aipe.electrical-design) in v0.3.0.

Stage: **graduated**, release `v0.3.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Simulation-Skills. Licence: `MIT`. Validation: `tested`.

Capabilities: circuit-simulation-tool-usage, control-analysis-tool-usage, mechanical-packaging, pcb-power-stage-review, field-analysis-problem-setup, digital-control-debugging.

How to start:

- Install: `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Needs, not installed by the command above: the simulation tool a skill names, only when that skill is followed (ngspice, python-control, KiCad, FreeCAD, an open field solver, or a commercial tool); none is needed for the commands here
- Self-test: `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-23)
- First command: `python AIPE-Simulation-Skills/scripts/list_skills.py`
- Documentation: https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md

Tasks:

- Follow a written procedure for a switching-converter circuit simulation in ngspice, LTspice, PLECS, SIMetrix/SIMPLIS or Simulink (`circuit-simulation-tool-usage`). Usual next step: `aipe.electrical-design`.
- Analyse an averaged converter control loop with python-control, or debug loop stability in PLECS or LTspice (`control-analysis-tool-usage`). Usual next step: `aipe.electrical-design`.
- Port and debug a converter control loop on a DSP, MCU or FPGA: ADC and PWM timing, fixed-point scaling, latency (`digital-control-debugging`).
- Choose and set up a finite-element field analysis for a converter part: physics, boundary conditions, convergence plan (`field-analysis-problem-setup`). Usual next step: `aipe.field-simulation`.
- Review a converter power-stage PCB in KiCad: current paths, gate loop, creepage, ERC and DRC evidence (`pcb-power-stage-review`). Usual next step: `aipe.pcb-agent`.
- Plan converter mechanical packaging in FreeCAD: envelope, mounting, keep-outs, interference checks (`mechanical-packaging`). Usual next step: `aipe.cad-agent`.

- [ANSYS](https://www.ansys.com/): commercial; optional; interfaces: scripting.
- [CalculiX](https://www.calculix.de/): open_source; optional; interfaces: cli, inp.
- [COMSOL](https://www.comsol.com/): commercial; optional; interfaces: java-api, batch.
- [Elmer FEM](https://github.com/ElmerCSC/elmerfem): open_source; optional; interfaces: cli, sif.
- [FreeCAD](https://www.freecad.org/): open_source; optional; interfaces: python, cli.
- [GetDP](https://getdp.info/): open_source; optional; interfaces: cli, pro.
- [Gmsh](https://gmsh.info/): open_source; optional; interfaces: cli, python.
- [KiCad](https://www.kicad.org/): open_source; optional; interfaces: cli, ipc, python.
- [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html): free_proprietary; optional; interfaces: batch, netlist.
- [MATLAB / Simulink](https://www.mathworks.com/products/simulink.html): commercial; optional; interfaces: matlab, batch.
- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli, netlist.
- [openEMS](https://www.openems.de/): open_source; optional; interfaces: python, octave.
- [PLECS](https://www.plexim.com/plecs): commercial; optional; interfaces: scripting, xml-rpc.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- [python-control](https://python-control.org/): open_source; optional; interfaces: python.
- [SIMetrix / SIMPLIS](https://www.simetrix.co.uk/): commercial; optional; interfaces: scripting, netlist.
- Limitation: Executed by this repository: the python-control buck example and one ideal ngspice buck netlist (Ubuntu CI installs ngspice 42 and fails if the test is skipped), plus skill-catalogue validation. Everything else is written procedure.
- Limitation: The quickstart self-test (scripts/validate_skills.py) checks that the thirteen skill folders, skills.json, README and version agree. A pass does not show that any simulation tool is installed or that a skill's procedure gives a correct engineering result.
- Limitation: Skills for LTspice, PLECS, MATLAB/Simulink, SIMetrix/SIMPLIS, ANSYS and COMSOL are written procedures only: this repository bundles no vendor software, models or libraries and has not executed those tools.
- Limitation: FreeCAD, KiCad, FEA solvers and MCP connectors are not executed by this repository; their skills remain procedural guidance.
- Limitation: The executed dual-active-bridge simulation, waveform analysis and control baseline that versions up to 0.2.1 contained are provided by AIPE-Electrical-Design from its v0.3.0.
- Limitation: No measurements or full Engineering State round-trip adapter claimed.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/README.md)
- [Documentation: docs/tool-policy.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/tool-policy.md)
- [Documentation: docs/core-mapping.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/core-mapping.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/architecture.md)
- [Documentation: docs/development.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/development.md)
- [Documentation: skills.json](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/skills.json)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/validation.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/CHANGELOG.md)

## AIPE Thermal Design

Analytical thermal design evaluation for power semiconductors and their cooling (SI units), independent of the converter topology: switch positions with paralleled devices on shared heat sinks or cold plates, junction / case / sink temperatures with the electrothermal loop closed, junction-temperature ripple over the repetition period from a loss profile and a Foster or Cauer impedance, sets of operating points (sized on the worst, weighted means); plate-fin heat-sink correlation model (natural and forced convection, pressure drop and fan operating point, fin efficiency, spreading resistance, heat-load solve, seeded Pareto optimiser), steady-state shared-sink thermal networks with Foster/Cauer transient impedances, loss(Tj) &lt;-> Tj electrothermal iteration, natural / forced-air / liquid cold-plate comparison with explicit review items, Stage A heat-sink geometry screening with junction-limit checks, the AIPE 10 kW DAB case and a 100 kW inverter case with placeholder devices. No CFD, FEM or measured values.

Stage: **graduated**, release `v0.3.2`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Thermal-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: thermal-system-evaluation, junction-temperature-ripple, operating-set-thermal-evaluation, thermal-network-steady-state, thermal-network-transient-foster-cauer, electrothermal-iteration, cooling-concept-comparison, heatsink-correlation-model, heatsink-pareto-optimisation, heatsink-stage-a-screening, thermal-design-constraints.

How to start:

- Install: `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its GitHub tag; numpy, scipy and aipe-core come from PyPI)
- Self-test: `aipe-thermal self-test` (verified 2026-12-23)
- First command: `aipe-thermal inverter-case`
- Documentation: https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md

Tasks:

- Find the junction, case and sink temperatures of a converter's switch positions for given losses and cooling (`thermal-system-evaluation`). Usual next step: `aipe.field-simulation`.
- Check the junction-temperature ripple at the fundamental frequency from a loss profile (inverter switches) (`junction-temperature-ripple`).
- Close the electrothermal loop when device losses depend on junction temperature (`electrothermal-iteration`).
- Compare natural convection, forced air and a liquid cold plate for the same devices (`cooling-concept-comparison`). Usual next step: `aipe.cad-agent`, `aipe.field-simulation`.
- Size a plate-fin heat sink (natural or forced air) for a loss budget and a junction-temperature limit (`heatsink-stage-a-screening`). Usual next step: `aipe.cad-agent`, `aipe.field-simulation`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [Python with NumPy and SciPy](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: AIPE-Core is optional: aipe_thermal.stress and the inverter case read Component Stress documents with aipe-core 0.2.1 or later (the schema identifiers are those of Core 0.2.0, unchanged in 0.2.1); the rest of the package runs without it. The Engineering State mapping is done by the caller (AIPE-Workflows).
- Limitation: The 100 kW inverter case uses placeholder device and cold-plate data to show the ripple calculation; it is not a design result. docs/high-power.md lists what a liquid-cooled module design needs that the models do not have (chip cross-coupling, pin-fin coolers, coolant heating along the flow path, pump curves, lifetime).
- Limitation: Ripple model: junction-to-case impedance only, case and sink at their mean temperature, loss profile evaluated at the mean junction temperature, equal sharing between parallel devices. Cost is not modelled.
- Limitation: Tested means: analytic limit checks of every correlation, migrated unit tests of the networks, electrothermal loop, cooling comparison, screening and CLI, and regression comparisons against the numbers recorded by the AIPE DAB workflow run of 2026-10-21 (cooling 63.0 / 64.3 / 79.2 degC, Stage A knee 0.4405 K/W and 0.2783 kg, heat-sink model 1.426012 K/W and 1.609200 kg).
- Limitation: No CFD, FEM or measured validation of any heat sink, cold plate or device temperature; Stage B (FEM/CFD) is only flagged, not performed.
- Limitation: The DAB case uses stated placeholders (reference-design turn-off loss, same-family R_DS(on) temperature factor); device losses should come from the semiconductor database evaluator.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/AGENTS.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/models.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/validation.md)
- [Documentation: docs/high-power.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/high-power.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/CHANGELOG.md)

## AIPE Workflows

System-level engineering workflow engine executing typed, checkpointed task graphs over AIPE specialist capabilities (electrical design with circuit simulation, thermal and magnetics design, semiconductor and magnetics databases, field simulation, CAD and PCB agents), with local tool qualification, Engineering State provenance, cross-module feedback iterations, verification gates and report assembly; first benchmark is the simulation-driven 10 kW dual-active-bridge converter.

Stage: **graduated**, release `v0.5.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Workflows. Licence: `MIT`. Validation: `tested`.

Capabilities: engineering-workflow-execution, workflow-task-graph, capability-discovery-client, environment-tool-qualification, engineering-state-provenance, verification-gate-ledger, engineering-report-assembly, workflow-run-comparison.

How to start:

- Install: `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: only for `run`, not for install, self-test, describe or plan: the specialist packages, each installed from its release tag (docs/usage.md lists them; pip does not bring them with this package)
- Needs, not installed by the command above: only for the circuit tasks of `run`: ngspice; for the field tasks: Gmsh (Python wheel) and Elmer FEM; for the CAD tasks: FreeCAD providing freecadcmd; for the PCB tasks: KiCad 10 and AIPE-PCB-Agent 0.4.1 or newer in an environment of its own (its `aipe-pcb` script on PATH or in AIPE_PCB_CLI). A task whose tool is absent is reported as not executed
- Needs, not installed by the command above: only for validating Engineering States during `run` and `verify`: a checkout of AIPE-Core (--core)
- Self-test: `aipe-workflows self-test` (verified 2026-12-23)
- First command: `aipe-workflows describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md

Tasks:

- See which tasks of the 10 kW dual-active-bridge design workflow could run with what is installed, and why not (`workflow-task-graph`).
- Find which circuit, field, CAD and PCB tools are installed and pass a small qualification test (`environment-tool-qualification`).
- Run a converter design workflow from a specification to a checkpointed run record with hashed results (`engineering-workflow-execution`).
- Compare two workflow runs value by value within a stated relative tolerance (`workflow-run-comparison`).
- Assemble a review report of a run with results, gate statuses and the tasks that were not executed (`engineering-report-assembly`).

- [Elmer FEM](https://github.com/ElmerCSC/elmerfem): open_source; optional; interfaces: cli, sif.
- [FreeCAD](https://www.freecad.org/): open_source; optional; interfaces: cli, python.
- [Gmsh](https://gmsh.info/): open_source; optional; interfaces: python, cli.
- [KiCad](https://www.kicad.org/): open_source; optional; interfaces: cli.
- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Continuous integration executes 15 of the 18 DAB tasks on a clean Linux runner against tagged releases on every push (requirements, analytical SPS, ngspice Levels 1 and 2 with the convergence check, control baseline, waveform-informed magnetics, device screening and losses, cooling comparison and heat-sink screening, Gmsh/Elmer window and heat-sink FEM, FreeCAD transformer and heat-sink geometry, and two partial PCB builds with AIPE-PCB-Agent v0.4.1 and KiCad 10). A partial PCB build places the devices this run selected and runs ERC; it is not a board: nothing is routed and no DRC is run.
- Limitation: The three routed-board tasks are long-running (40 to 100 minutes per board), are not started by a normal run and are built in a weekly CI workflow. No board is clean yet: each has open connections, so its task fails with the counts and the cad_pcb gate is not passed. Only the bridge MOSFETs of the boards follow the run; track and pour widths, gate drive, spacing classes, heat sink and magnetics on the boards are AIPE-PCB-Agent's requirement-file values. Routed-board results are not in the Linux reference and are not compared with stored values (the control board's routing counts depend on machine speed).
- Limitation: `aipe-workflows self-test` exercises the engine alone on a built-in three-task graph (planning, execution, checkpoints, artifact hashes, gates, not-executed reporting, input change, run comparison). It calls no specialist capability and no circuit, field, CAD or PCB tool, validates no Engineering State against AIPE-Core unless a checkout is present, and shows nothing about any result of the DAB workflow.
- Limitation: Elmer FEM in CI is a rolling nightly package that cannot be pinned; its version is recorded with every run and the FEM results are checked within the mesh-convergence spread, not bit for bit.
- Limitation: CFD, manufacturer SPICE models (Level 3), measurement and hardware stages are not part of the task graph.
- Limitation: Specialist results are analytical correlations, manufacturer data or executed numerical models with stated validity ranges; none is a measured value.
- Limitation: A completed workflow run establishes software and simulation gates only; engineering review, experimental measurement and hardware qualification are separate statuses that this engine never asserts.
- Limitation: Capability discovery reads manifests as data; it does not execute connectors or install software.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/AGENTS.md)
- [Documentation: docs/usage.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/usage.md)
- [Documentation: docs/reproducibility.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/reproducibility.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/architecture.md)
- [Documentation: docs/execution-envelope.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/execution-envelope.md)
- [Documentation: src/aipe_workflows/definitions/converter_dab/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/src/aipe_workflows/definitions/converter_dab/README.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/examples/dab-10kw/README.md)

## AIPE Academy

Original, AI-native Power and Energy Engineering curriculum in four domains (Foundations, Power Electronics, Power Systems, Renewable Energy) with reproducible Python labs, a verified MIT OpenCourseWare academic baseline, and a shared Codex skill / Claude Code plugin.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/FulongLi/AIPE-Academy. Licence: `CC-BY-4.0`. Validation: `tested`.

Capabilities: guided-engineering-education, open-source-converter-labs, reproducible-engineering-labs, academic-reference-baseline, codex-skill, claude-code-plugin.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

Used by (derived from declared dependencies): `aipe.presentation`.

- [Matplotlib](https://matplotlib.org/): open_source; optional; interfaces: python.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Most modules remain outlines or planned; one complete reference lesson exists per domain.
- Limitation: Labs are ideal analytical or numerical teaching models, not hardware validation.
- Limitation: The MIT OpenCourseWare baseline is a scope reference; AIPE Academy is not affiliated with or endorsed by MIT.
- [Documentation: README.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/README.md)
- [Documentation: docs/architecture.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/docs/architecture.md)
- [Documentation: docs/curriculum-guide.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/docs/curriculum-guide.md)
- [Documentation: docs/plugin-installation.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/docs/plugin-installation.md)
- [Documentation: docs/website-integration.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/docs/website-integration.md)
- [Documentation: docs/ecosystem-v0.1.md](https://github.com/FulongLi/AIPE-Academy/blob/d98428c21ff6a77e4b8d16d9690a077efaa639c3/docs/ecosystem-v0.1.md)

## AIPE Doc

AIPE-branded HTML document and slide templates (A4 and 16:9 print layouts) with shared stylesheets, a link/asset validator and a preview server; the engineering review package of AIPE-Workflows is rendered in the document layout.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/AIPE-Labs/AIPE-Doc. Licence: `MIT`. Validation: `schema_validated`.

Capabilities: engineering-document-templates, html-report-presentation.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Node.js](https://nodejs.org/): open_source; optional; interfaces: cli.
- Limitation: check.mjs validates local links, ids and language pairs of the shipped templates; it does not validate engineering content.
- Limitation: PDF export relies on the browser print engine; no automated PDF generation is included.
- Limitation: Repository content has no declared licence (NOASSERTION); brand assets are AIPE Labs material.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Doc/blob/543d5e6a1c264cac2a81992900104fffc32e964e/README.md)
- [Documentation: docs/guide.html](https://github.com/AIPE-Labs/AIPE-Doc/blob/543d5e6a1c264cac2a81992900104fffc32e964e/docs/guide.html)
- [Documentation: templates/report-engineering.html](https://github.com/AIPE-Labs/AIPE-Doc/blob/543d5e6a1c264cac2a81992900104fffc32e964e/templates/report-engineering.html)

## AIPE IEEE Paper Agent

Evidence-linked research planning and IEEE venue-specific manuscript production.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/FulongLi/AIPE-IEEE-Paper-Agent. Licence: `NOASSERTION`. Validation: `tested`.

Capabilities: research-evidence-planning, ieee-manuscript-production.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Semantic Core mapping only; no automatic state converter.
- Limitation: Static checks do not verify citation truth or compile a PDF.
- Limitation: Repository-wide licence is unresolved; third-party assets retain rights.
- [Documentation: README.md](https://github.com/FulongLi/AIPE-IEEE-Paper-Agent/blob/5192c621f4d1d53a40734aca62c0d180afc99194/README.md)
- [Documentation: docs/aipe-integration.md](https://github.com/FulongLi/AIPE-IEEE-Paper-Agent/blob/5192c621f4d1d53a40734aca62c0d180afc99194/docs/aipe-integration.md)

## Open Engineering Tool Catalogue

Community-curated external engineering tools with dated maintenance, licence and automation evidence.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/FulongLi/awesome-open-source-power-electronics. Licence: `NOASSERTION`. Validation: `tested`.

Capabilities: external-tool-discovery, external-tool-maintenance-audit.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli.
- Limitation: No external solver or MCP execution validated. Catalogue inclusion does not imply AIPE support.
- [Documentation: README.md](https://github.com/FulongLi/awesome-open-source-power-electronics/blob/2ff81b28669d8c9a27a150eb2b2fd85bb70a76a5/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/FulongLi/awesome-open-source-power-electronics/blob/2ff81b28669d8c9a27a150eb2b2fd85bb70a76a5/CONTRIBUTING.md)
- [Documentation: generated/audit.md](https://github.com/FulongLi/awesome-open-source-power-electronics/blob/2ff81b28669d8c9a27a150eb2b2fd85bb70a76a5/generated/audit.md)

## AIPE Labs Presentation

Jekyll presentation and stable public URLs for Registry capabilities and Academy lessons.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/FulongLi/Spirit-Connect-AIPE-Labs. Licence: `CC-BY-4.0`. Validation: `tested`.

Capabilities: ecosystem-presentation, academy-publication.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Jekyll](https://jekyllrb.com/): open_source; required; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Presentation validation does not validate engineering claims.
- Limitation: Deployment follows reviewed PR merges; no live deployment performed.
- Limitation: Registry initialization has a local-only baseline until upstream empty-repository permissions are resolved.
- [Documentation: README.md](https://github.com/FulongLi/Spirit-Connect-AIPE-Labs/blob/ac14b440f84efe197cfbcfb9d3e41e4f70b1301d/README.md)
- [Documentation: docs/ecosystem-v0.1.md](https://github.com/FulongLi/Spirit-Connect-AIPE-Labs/blob/ac14b440f84efe197cfbcfb9d3e41e4f70b1301d/docs/ecosystem-v0.1.md)

## AIPE Sketcher

AI-powered electrical drawings for power electronics and power engineering. Renders explicit descriptions into SVG circuit schematics, single-line diagrams, control block diagrams and phasor diagrams, each read back from the drawing and checked against its description, with validation reports and provenance; installable as a Codex and Claude Code plugin.

Stage: **incubating**, no tagged release pinned. Group: periphery.

Repository: https://github.com/FulongLi/AIPE-Sketcher. Licence: `MIT AND CC0-1.0`. Validation: `tested`.

Capabilities: schematic-generation, circuit-connectivity-validation.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli, gui.
- [OpenAI Codex](https://github.com/openai/codex): open_source; optional; interfaces: cli, gui.
- [Inkscape](https://inkscape.org/): open_source; optional; interfaces: cli, gui.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Explicit Circuit IR and complete Core validation are required separately; no device sizing or physical results are inferred.
- [Documentation: README.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/README.md)
- [Documentation: docs/README.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/docs/README.md)
- [Documentation: docs/plugins.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/docs/plugins.md)
- [Documentation: docs/cli.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/docs/cli.md)
- [Documentation: docs/engineering-state.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/docs/engineering-state.md)
- [Documentation: docs/architecture.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/docs/architecture.md)
- [Documentation: LICENSE](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/LICENSE)
- [Documentation: THIRD_PARTY_NOTICES.md](https://github.com/FulongLi/AIPE-Sketcher/blob/21b393ed5216a3c366598681efb5471d06997a68/THIRD_PARTY_NOTICES.md)

## Stages and groups

Capabilities are **graduated** or **incubating**. The Registry assigns the stage; a repository cannot
declare itself graduated. Graduated means: reviewed, living under https://github.com/AIPE-Labs/ and pinned
here at a tagged release. Incubating capabilities are work in progress and may change or move.

Capabilities are also listed in two groups. The **design flow** is what a converter design passes
through: contracts, data, design, simulation, CAD, PCB and the workflow that connects them.
**Periphery** is everything around it: teaching, publishing, presentation and catalogues. The group
says nothing about quality or stage.
The same information is machine-readable in `graduation.json`.

### Graduated capabilities

#### Design flow

| Capability | Type | Maturity | Integration | Release | Canonical repository |
| --- | --- | --- | --- | --- | --- |
| AIPE CAD Agent (`aipe.cad-agent`) | tool | prototype | mapped | `v0.3.0` | [Repository](https://github.com/AIPE-Labs/AIPE-CAD-Agent) |
| AIPE Core (`aipe.core`) | standard | prototype | native | `v0.2.3` | [Repository](https://github.com/AIPE-Labs/AIPE-Core) |
| AIPE Electrical Design (`aipe.electrical-design`) | tool | prototype | mapped | `v0.6.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Electrical-Design) |
| AIPE Field Simulation (`aipe.field-simulation`) | tool | prototype | mapped | `v0.3.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Field-Simulation) |
| AIPE Magnetics Database (`aipe.magnetics-database`) | tool | prototype | native | `v0.5.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Magnetics-Database) |
| AIPE Magnetics Design (`aipe.magnetics-design`) | tool | prototype | native | `v0.8.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Magnetics-Design) |
| AIPE PCB Agent (`aipe.pcb-agent`) | tool | prototype | mapped | `v0.4.1` | [Repository](https://github.com/AIPE-Labs/AIPE-PCB-Agent) |
| AIPE Registry (`aipe.registry`) | registry | usable | none | `v0.4.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Registry) |
| AIPE Semiconductor Database (`aipe.semiconductor-database`) | database | usable | mapped | `v3.6.0` | [Repository](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database) |
| AIPE Simulation Skills (`aipe.simulation-skills`) | skill_collection | usable | mapped | `v0.3.1` | [Repository](https://github.com/AIPE-Labs/AIPE-Simulation-Skills) |
| AIPE Thermal Design (`aipe.thermal-design`) | tool | prototype | mapped | `v0.3.2` | [Repository](https://github.com/AIPE-Labs/AIPE-Thermal-Design) |
| AIPE Workflows (`aipe.workflows`) | tool | prototype | native | `v0.5.1` | [Repository](https://github.com/AIPE-Labs/AIPE-Workflows) |

### Incubating capabilities

#### Periphery

| Capability | Type | Maturity | Integration | Release | Canonical repository |
| --- | --- | --- | --- | --- | --- |
| AIPE Academy (`aipe.academy`) | education | prototype | mapped | untagged | [Repository](https://github.com/FulongLi/AIPE-Academy) |
| AIPE Doc (`aipe.doc`) | presentation | prototype | none | untagged | [Repository](https://github.com/AIPE-Labs/AIPE-Doc) |
| AIPE IEEE Paper Agent (`aipe.ieee-paper-agent`) | agent | usable | mapped | untagged | [Repository](https://github.com/FulongLi/AIPE-IEEE-Paper-Agent) |
| Open Engineering Tool Catalogue (`aipe.open-source-catalogue`) | catalogue | usable | none | untagged | [Repository](https://github.com/FulongLi/awesome-open-source-power-electronics) |
| AIPE Labs Presentation (`aipe.presentation`) | presentation | prototype | none | untagged | [Repository](https://github.com/FulongLi/Spirit-Connect-AIPE-Labs) |
| AIPE Sketcher (`aipe.sketch`) | tool | usable | mapped | untagged | [Repository](https://github.com/FulongLi/AIPE-Sketcher) |
