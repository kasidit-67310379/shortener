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
        key = self._key(link.code)
        if not self.r.hsetnx(key, "url", link.url):
            raise ValueError(f"รหัส {link.code} มีอยู่แล้ว")
        self.r.hset(
            key,
            mapping={
                "clicks": link.clicks,
                "created_at": link.created_at,
            },
        )

    def get(self, code: str) -> Link | None:
        data = self.r.hgetall(self._key(code))
        if not data:
            return None
        return Link(
            code=code,
            url=data["url"],
            clicks=int(data["clicks"]),
            created_at=data["created_at"],
        )

    def increment_clicks(self, code: str) -> None:
        key = self._key(code)
        if self.r.exists(key):
            self.r.hincrby(key, "clicks", 1)

    def ping(self) -> None:
        self.r.ping()
