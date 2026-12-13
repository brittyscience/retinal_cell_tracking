

## Project Objective

To explore computer vision approaches to solve the given problem
and document my approach and progress throughout the process.

## Project Goals

1. Identify the cell type.
2. Manually mark the cell boundaries.
3. Develop a computational method to automatically identify
   cell types and mark their boundaries.
4. Apply the detection scheme across the video frames so that
   individual cell positions can be tracked over time.
5. Visualize the movement paths of each identified cell.

## Methodological Approach *subject to change

Modular approach will be used in this project. It is done by breaking down
the problem into smaller computational tasks separately. They may include all of the following methods below, or partily, depends on how workflow goes:

Jupyter notebooks are used mainly as a playground to explore different methods, getting familar with the coding related to computer vision, and evaluate results. 

At one point, either simulaneously or in sequence, working code will be written in python script, using the modular approach and possible print line for each function at first to satisfiy my learning style, both high level and low level AND to make troubleshooting, improvement andd debugging more effective. 

The last working step would be one python script to do all of the goals above.



## Proposed Research and Computational Workflow

```mermaid
flowchart TD
    A[Retinal Video Data]

    A --> B[Examine Video and Image Properties]
    A --> C[Identify Cell Types]

    B --> D[Improve Image Quality and Contrast]
    C --> E[Manually Mark Cell Boundaries]

    D --> F[Automatically Detect Cells]
    E --> F

    F --> G[Automatically Identify Cell Types and Boundaries]
    G --> H[Apply the Detection Method Across Video Frames]
    H --> I[Track Individual Cell Positions Over Time]
    I --> J[Visualize Individual Cell Movement Paths]

    classDef computational fill:#dbeafe,stroke:#6484aa,color:#1e3a5f
    classDef biological fill:#dcfce7,stroke:#339478,color:#14532d

    class B,D,F,G,H,I,J computational
    class C,E biological
```

*Figure 1. Proposed research and computational workflow
for identifying and tracking retinal cells.*

- **Blue:** Computational investigation
- **Green:** Biological investigation and manual marking


## Computational Tasks

### 1. Video Loading and Characterization
- [x] Load the retinal video.
- [x] Examine video properties.
- [x] Examine image dimensions, data types, and channels.
- [x] Examine pixel intensity values.

### 2. Cell Identification and Image Preprocessing
- [ ] Investigate cell types and their morphological properties.
- [x] Explore contrast enhancement.
- [ ] Investigate noise reduction methods.
- [x] Manually identify cells and mark their boundaries. ** one cell so far, not all** 

### 3. Automated Cell Identification and Segmentation
- [x] Explore intensity-based thresholding.
- [x] Develop a method to automatically detect individual cells. ** need optimization** 
- [ ] Develop a method to identify cell types.
- [ ] Develop a method to automatically mark cell boundaries.

### 4. Cell Tracking ** One cell so far**
- [x] Apply the detection scheme across consecutive video frames.
- [x] Determine individual cell positions.
- [ ] Track the same cells over time.

### 5. Visualization
- [x] Visualize individual cell movement paths.
- [ ] Evaluate results and identify limitations.


**Disclaimer:**  Information above is subject to change as the project is being developed and my understanding of the work , literature review, and my approach to problem solving evolves to ensure flexibility and effectiveness of the approach. There is no one-size-fits-all approach when it comes to solving fun puzzles. 