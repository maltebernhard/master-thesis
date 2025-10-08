# Master Thesis: Dynamically Leveraging Sensorimotor Regularities by Integrating Perception and Behavior Generation

This repository contains the LaTeX source code for my Master's thesis submitted to the Technical University of Berlin in March 2025.

Currently, I am working on publishing a paper based on this thesis, which I will reference here once it has been accepted.

## Abstract

This thesis presents a method for efficiently leveraging sensorimotor regularities (SMRs), which encode how an agent's motor commands modulate sensory input in relation with its environment. The work embeds this interaction structure in the Active InterCONnect (AICON) framework, wherein state estimation and action generation are tightly coupled. By modeling SMRs as active interconnections among relevant state, motor, and sensor components, an agent is equipped with capabilities of interactively perceiving its environment and actively increasing its robustness to disturbances through behavioral adaptation.

## Implementation

The complete source code implementation of the model, simulation environment and experimental analysis described in this thesis is available in a separate repository:

**🔬 Implementation Repository: [github.com/maltebernhard/sensorimotor-regularities-integrated-perception-and-action](https://github.com/maltebernhard/sensorimotor-regularities-integrated-perception-and-action)**

## Compilation
Simply run:

```bash
python compile.py
```

The compiled PDF will be available in the `Compiled/` directory.

## Requirements

- LaTeX distribution (recommended: MiKTeX)
- BibTeX for bibliography processing
- Required LaTeX packages (see [Misc/00-preambel.tex](Misc/00-preambel.tex) for complete list)

## Author

**Malte Josua Bernhard**  
Student ID: 393246  
Computer Science, TU Berlin  
m.bernhard@campus.tu-berlin.de

**Supervisors:** Prof. Dr. Oliver Brock, Aravind Battaje, Alexander Koenig, Vito Mengers
**Examiners:** Prof. Dr. Oliver Brock, Prof. Dr. Marc Toussaint

## Date of Submission

March 4, 2025

## License

This work is submitted as part of academic requirements. Please respect academic integrity guidelines when referencing or using this work.
