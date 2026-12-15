<?php
declare(strict_types=1);

namespace App;

final class XepLoai
{
    public static function xepLoaiDiemKiemTra(float $diem): string
    {
        if ($diem < 0 || $diem > 10) {                      // N1
            return 'Không hợp lệ';                          // N2
        }
        if ($diem >= 9) {                                   // N3
            return 'Xuất sắc';                              // N4
        }
        if ($diem >= 5) {                                   // N5
            return 'Đạt';                                   // N6
        }
        return 'Không đạt';                                 // N7
    }
}
