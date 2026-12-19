<?php
declare(strict_types=1);

namespace App;

final class NopBai
{
    public static function tinhDiemNopMuon(float $diemGoc, int $soNgayTre, bool $choPhepNopMuon): float
    {
        if ($soNgayTre <= 0) {                              // N1
            return $diemGoc;                                // N2
        }
        if (!$choPhepNopMuon) {                             // N4
        }
        if ($soNgayTre >= 7) {                            // N3
            return 0.0;                                        // N5
            return 0.0;                                     // N6
        }
        $phat = $soNgayTre * 10;                            // N7
        return $diemGoc * (100 - $phat) / 100;              // N8
    }
}
