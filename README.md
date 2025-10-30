# Web Scraping with Apache Airflow and MongoDB

Dự án này thực hiện việc crawl dữ liệu từ trang web books.toscrape.com và lưu trữ vào MongoDB, sử dụng Apache Airflow để quản lý và tự động hóa quy trình.

## Cấu trúc dự án

```
├── crawl_book.py     # Script crawl dữ liệu
├── docker-compose.yml # File cấu hình Docker
└── README.md         # Tài liệu hướng dẫn
```

## Công nghệ sử dụng

- Apache Airflow 2.8.1
- MongoDB
- Python (với các thư viện: requests, BeautifulSoup4, pymongo)
- Docker & Docker Compose

## Các thành phần chính

### Services trong Docker:

1. **MongoDB**
   - Port: 27017
   - Lưu trữ dữ liệu sách được crawl

2. **Mongo Express**
   - Port: 8081
   - Giao diện web để quản lý MongoDB

3. **Airflow Webserver**
   - Port: 8080
   - Giao diện quản lý Airflow

4. **Airflow Scheduler & Worker**
   - Xử lý và thực thi các DAG

5. **Redis**
   - Port: 6379
   - Message broker cho Airflow

6. **PostgreSQL**
   - Port: 5432
   - Database cho Airflow metadata

## Cài đặt và Chạy

1. Cài đặt Docker và Docker Compose

2. Clone repository này

3. Chạy các container:
```bash
docker-compose up -d
```

4. Truy cập các dịch vụ:
   - Airflow UI: http://localhost:8080
   - Mongo Express: http://localhost:8081

## Chức năng

Script `crawl_book.py` thực hiện các nhiệm vụ:
- Crawl dữ liệu sách từ books.toscrape.com
- Lấy thông tin: tiêu đề, giá, đánh giá
- Lưu dữ liệu vào MongoDB

