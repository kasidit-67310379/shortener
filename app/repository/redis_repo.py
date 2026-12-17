"""repository ที่เก็บข้อมูลใน Redis (บทที่ 4: ผู้เรียนเขียนเอง)

ลิงก์หนึ่งอันเก็บเป็น hash หนึ่งก้อน key = "link:<รหัส>" มี field url, clicks, created_at
ดูในเครื่องได้ด้วย:  redis-cli HGETALL link:abc123
เทียบกับ sqlite.py: ทำงานแบบเดียวกันทุกเมธอด แค่เปลี่ยนจากคำสั่ง SQL เป็นคำสั่งของ Redis
"""

import redis

from app.repository.base import Link, LinkRepository

KEY_PREFIX = "link:"


class RedisLinkRepository(LinkRepository):
    def __init__(self, client: redis.Redis):
        # รับ client จากข้างนอก: แอปจริงส่ง redis.Redis ส่วน test ส่ง fakeredis.FakeRedis
        # client ต้องสร้างด้วย decode_responses=True เพื่อให้อ่านค่าออกมาเป็น str
        self.r = client

    def _key(self, code: str) -> str:
        return KEY_PREFIX + code

    def add(self, link: Link) -> None:
        # TODO 1: บันทึกลิงก์เป็น hash ที่ key self._key(link.code)
        #   - ใช้ self.r.hsetnx(key, "url", link.url) ซึ่งคืน False ถ้ามี field นี้อยู่แล้ว
        #     ถ้าได้ False ให้ raise ValueError("รหัส ... มีอยู่แล้ว") (กันรหัสซ้ำ)
        #   - จากนั้นใช้ self.r.hset(key, mapping={...}) เขียน clicks และ created_at
        raise NotImplementedError("TODO 1: เขียน add()")

    def get(self, code: str) -> Link | None:
        # TODO 2: อ่าน hash ด้วย self.r.hgetall(key) ได้ dict (ถ้าไม่มี key จะได้ dict ว่าง)
        #   dict ว่างให้คืน None ไม่อย่างนั้นสร้าง Link(...) อย่าลืมแปลง clicks เป็น int
        raise NotImplementedError("TODO 2: เขียน get()")

    def increment_clicks(self, code: str) -> None:
        # TODO 3: เพิ่ม clicks ขึ้น 1 ด้วย self.r.hincrby(key, "clicks", 1)
        #   ทำเฉพาะเมื่อ self.r.exists(key) ไม่อย่างนั้นจะได้ hash ที่ไม่มี url
        raise NotImplementedError("TODO 3: เขียน increment_clicks()")

    def ping(self) -> None:
        # TODO 4: เรียก self.r.ping() ถ้าต่อ Redis ไม่ได้จะโยน redis.ConnectionError เอง
        raise NotImplementedError("TODO 4: เขียน ping()")
