<?php
declare(strict_types=1);

namespace Tests\Unit;

use App\GhiDanh;
use PHPUnit\Framework\TestCase;

/**
 * Kết quả mong đợi lấy từ đặc tả R03.1 - R03.4, không lấy từ kết quả chạy code.
 * Tên phương thức theo mã ca kiểm thử TC03.x trong Chương 5.
 */
final class GhiDanhTest extends TestCase
{
    // TC03.01 - P1: N1 -> N2 (R03.1)
    public function testTC03_01_khoaChuaMo(): void
    {
        $this->assertSame('Khóa học chưa mở', GhiDanh::kiemTraGhiDanh('dong', true, 10, 30));
    }

    // TC03.02 - P2: N1 -> N3 -> N4 (R03.2)
    public function testTC03_02_ngoaiThoiGianGhiDanh(): void
    {
        $this->assertSame('Ngoài thời gian ghi danh', GhiDanh::kiemTraGhiDanh('mo', false, 10, 30));
    }

    // TC03.03 - P3: N1 -> N3 -> N5 -> N6 (R03.3)
    public function testTC03_03_khoaDay(): void
    {
        $this->assertSame('Khóa học đã đầy', GhiDanh::kiemTraGhiDanh('mo', true, 30, 30));
    }

    // TC03.04 - P4: N1 -> N3 -> N5 -> N7 (R03.4)
    public function testTC03_04_hopLe(): void
    {
        $this->assertSame('Hợp lệ', GhiDanh::kiemTraGhiDanh('mo', true, 29, 30));
    }

    // TC03.05 - Biên dưới R03.3: sĩ số 0 (R03.4)
    public function testTC03_05_siSoBangKhong(): void
    {
        $this->assertSame('Hợp lệ', GhiDanh::kiemTraGhiDanh('mo', true, 0, 30));
    }
}
