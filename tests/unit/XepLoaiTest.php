<?php
declare(strict_types=1);

namespace Tests\Unit;

use App\XepLoai;
use PHPUnit\Framework\TestCase;

final class XepLoaiTest extends TestCase
{
    public function testTC04_01_diemAmKhongHopLe(): void
    {
        $this->assertSame('Không hợp lệ', XepLoai::xepLoaiDiemKiemTra(-1.0));
    }

    public function testTC04_02_diemXuatSac(): void
    {
        $this->assertSame('Xuất sắc', XepLoai::xepLoaiDiemKiemTra(10.0));
    }

    public function testTC04_03_diemDat(): void
    {
        $this->assertSame('Đạt', XepLoai::xepLoaiDiemKiemTra(7.0));
    }

    public function testTC04_04_diemKhongDat(): void
    {
        $this->assertSame('Không đạt', XepLoai::xepLoaiDiemKiemTra(3.0));
    }

    public function testTC04_05_diemTrenMuoiKhongHopLe(): void
    {
        $this->assertSame('Không hợp lệ', XepLoai::xepLoaiDiemKiemTra(11.0));
    }

    public function testTC04_06_bienDuoiKhongDat(): void
    {
        $this->assertSame('Không đạt', XepLoai::xepLoaiDiemKiemTra(0.0));
    }

    public function testTC04_07_bienDuoiDat(): void
    {
        $this->assertSame('Đạt', XepLoai::xepLoaiDiemKiemTra(5.0));
    }

    public function testTC04_08_bienDuoiXuatSac(): void
    {
        $this->assertSame('Xuất sắc', XepLoai::xepLoaiDiemKiemTra(9.0));
    }

    // Bổ sung (BVA sát biên). Khai báo AI: Claude hỗ trợ viết, nhóm đã rà soát và chạy lại.
    public function testTC04_09_satBienTrenKhongHopLe(): void
    {
        $this->assertSame('Không hợp lệ', XepLoai::xepLoaiDiemKiemTra(10.1));
    }

    public function testTC04_10_satBienDuoiXuatSacLaDat(): void
    {
        $this->assertSame('Đạt', XepLoai::xepLoaiDiemKiemTra(8.9));
    }

    public function testTC04_11_satBienDuoiDatLaKhongDat(): void
    {
        $this->assertSame('Không đạt', XepLoai::xepLoaiDiemKiemTra(4.9));
    }
}
