<?php
declare(strict_types=1);

namespace App;

final class GhiDanh
{
    public static function kiemTraGhiDanh(
        string $trangThaiKhoa,
        bool $trongThoiGianGhiDanh,
        int $siSoHienTai,
        int $siSoToiDa
    ): string {
        if ($trangThaiKhoa !== 'mo') {                      // N1
            return 'Khóa học chưa mở';                      // N2
        }
        if (!$trongThoiGianGhiDanh) {                       // N3
            return 'Ngoài thời gian ghi danh';              // N4
        }
        if ($siSoHienTai >= $siSoToiDa) {                   // N5
            return 'Khóa học đã đầy';                       // N6
        }
        return 'Hợp lệ';                                    // N7
    }
}
