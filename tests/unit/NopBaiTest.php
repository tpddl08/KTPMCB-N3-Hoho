<?php
declare(strict_types=1);

namespace Tests\Unit;

use App\NopBai;
use PHPUnit\Framework\TestCase;

final class NopBaiTest extends TestCase
{
    public function testTC05_01_nopDungHan(): void
    {
        $this->assertSame(80.0, NopBai::tinhDiemNopMuon(80.0, 0, true));
    }
    public function testTC05_02_khongChoNopMuon(): void
    {
        $this->assertSame(0.0, NopBai::tinhDiemNopMuon(80.0, 2, false));
    }
    public function testTC05_03_treQua7Ngay(): void
    {
        $this->assertSame(0.0, NopBai::tinhDiemNopMuon(80.0, 8, true));
    }
    public function testTC05_04_treHaiNgay(): void
    {
        $this->assertSame(64.0, NopBai::tinhDiemNopMuon(80.0, 2, true));
    }
    public function testTC05_05_treMotNgay(): void
    {
        $this->assertSame(72.0, NopBai::tinhDiemNopMuon(80.0, 1, true));
    }
    public function testTC05_06_treBayNgay(): void
    {
        $this->assertSame(24.0, NopBai::tinhDiemNopMuon(80.0, 7, true));
    }

    // Bổ sung (BVA / lớp tương đương). Khai báo AI: Claude hỗ trợ viết, nhóm đã rà soát và chạy lại.
    public function testTC05_07_nopSomSoNgayTreAm(): void
    {
        $this->assertSame(80.0, NopBai::tinhDiemNopMuon(80.0, -1, true));
    }

    public function testTC05_08_treBayNgayKhongChoNopMuon(): void
    {
        $this->assertSame(0.0, NopBai::tinhDiemNopMuon(80.0, 7, false));
    }

    public function testTC05_09_diemGocBangKhong(): void
    {
        $this->assertSame(0.0, NopBai::tinhDiemNopMuon(0.0, 3, true));
    }
}
