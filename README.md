# DistInfo

A lightweight Windows utility for viewing detailed information about physical drives and partitions through a clean graphical interface.

DistInfo provides quick access to disk models, serial numbers, storage capacity, media types, partition layouts, volume labels, file systems, and drive mappings without requiring users to navigate through multiple Windows management tools.

---

## Features

### Physical Drive Information

* Disk number identification
* Drive model detection
* Serial number retrieval
* Capacity reporting
* Media type detection
* Automatic hardware enumeration

### Partition Information

* Partition mapping
* Drive letter assignment
* Volume labels
* File system information
* Partition type details
* Partition size reporting

### Export Functionality

* Export all discovered information
* Human-readable text output
* Quick inventory generation
* Hardware documentation support

### User Interface

* Simple desktop GUI
* Fast refresh capability
* Live drive selection
* Partition drill-down view
* Lightweight operation

---

## Screenshots

Add screenshots to the `/screenshots` directory and reference them here.

```text
screenshots/
└── preview.png
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/git-keysh/DistInfo.git
cd DistInfo
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run

```bash
python src/distinfo.py
```

---

## Requirements

* Windows 10 or newer
* Python 3.9+
* WMI support enabled

---

## Dependencies

```text
WMI
pywin32
```

Install manually if needed:

```bash
pip install WMI pywin32
```

---

## Project Structure

```text
DistInfo/
├── README.md
├── LICENSE
├── requirements.txt
├── src/
│   └── distinfo.py
├── screenshots/
│   └── preview.png
└── .gitignore
```

---

## Use Cases

* Identifying USB drives before formatting
* Determining Linux installation targets
* Hardware inventory collection
* Storage diagnostics
* System administration
* Repair and maintenance workflows
* Disk verification and auditing

---

## Why DistInfo?

Windows spreads disk information across several tools such as Disk Management, Device Manager, and PowerShell.

DistInfo brings the most useful storage information together into a single lightweight interface, making it easier to identify exactly which drive and partition you are working with before making changes.

---

## Roadmap

### Planned Features

* SMART health monitoring
* Drive temperature reporting
* NVMe information support
* Storage benchmark tools
* JSON export
* CSV export
* Dark mode
* Portable executable releases
* Drive health indicators
* GPT/MBR detection

---

## Contributing

Contributions, improvements, bug reports, and feature requests are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a pull request

---

## License

MIT License

---

Built for users who need accurate drive information without unnecessary complexity.