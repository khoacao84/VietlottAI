# VietlottAI Architecture

Version: 2.4.0 (Draft)

---

# Project Structure

```
VietlottAI/

├── run.py
├── README.md
├── ROADMAP.md
├── CHANGELOG.md
├── ARCHITECTURE.md

├── analysis/
├── benchmark/
├── core/
├── domain/
├── prediction/
├── strategies/
├── tools/
├── training/

├── storage/
│   ├── database/
│   ├── models/
│   ├── reports/
│   ├── exports/
│   └── cache/

└── tests/
```

---

# Module Responsibilities

## core/

Business logic dùng chung.

Ví dụ:

- downloader
- parser
- repository
- database
- importer

Core không chứa AI.

---

## training/

Huấn luyện AI.

Ví dụ:

- dataset_builder
- feature_cache
- trainer

---

## prediction/

Sinh dự đoán.

Ví dụ:

- predictor
- ranking
- probability

---

## analysis/

Đánh giá kết quả.

Ví dụ:

- statistics
- comparison
- hit rate

---

## benchmark/

Đánh giá mô hình.

Ví dụ:

- benchmark runner
- historical testing

---

## strategies/

Các chiến lược chọn số.

Ví dụ:

- Hot Strategy
- Cold Strategy
- Hybrid Strategy

---

## domain/

Business Models.

Ví dụ:

Draw

Ticket

Prediction

FeatureVector

Không chứa logic.

---

## storage/

Lưu toàn bộ dữ liệu sinh ra.

database/

models/

reports/

exports/

cache/

---

## tools/

Các script hỗ trợ.

Ví dụ:

- import dữ liệu
- migrate database
- debug
- test thủ công

Không chứa business logic.

---

## tests/

Unit Test.

Chỉ dùng để kiểm thử.

---

# Design Principles

## 1.

run.py là Entry Point duy nhất.

---

## 2.

Repository chỉ đọc và ghi dữ liệu.

Không xử lý AI.

---

## 3.

Feature Engineering nằm trong training/.

---

## 4.

Business Model nằm trong domain/.

---

## 5.

Không module nào truy cập SQLite trực tiếp ngoài repository/database.

---

## 6.

Mỗi Sprint phải:

- chạy được
- có test
- có commit
- có tag

---

# Data Flow

```
Downloader

↓

Parser

↓

Importer

↓

Repository

↓

Feature Cache

↓

Dataset Builder

↓

Training

↓

Prediction

↓

Analysis
```

---

# Coding Style

- Ưu tiên dataclass cho Domain Model.
- Dùng pathlib thay cho chuỗi đường dẫn.
- Dùng type hint cho code mới.
- Không hardcode đường dẫn.
- Một module chỉ có một trách nhiệm.

---

# Long-term Goals

- Auto Update Database
- Auto Retrain
- Auto Prediction
- Benchmark Automation
- Report Generation
- Desktop Application