#include <assert.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include "hw123_candidate.h"

static void put_word(uint8_t *p, int16_t value)
{
    uint16_t bits = (uint16_t)value;
    p[0] = bits >> 8;
    p[1] = bits & 0xff;
}

int main(void)
{
    uint8_t bytes[14] = {0};
    hw123_sample_t sample;
    memset(&sample, 0x7f, sizeof sample);
    bytes[6] = 0x12; bytes[7] = 0x34; /* Nonzero temperature is not motion. */
    assert(!hw123_decode_candidate(bytes, &sample));
    for (unsigned axis = 0; axis < 3; ++axis) {
        assert(sample.raw_g[axis] == 0 && sample.corrected_g[axis] == 0);
    }

    /* Six dominant-axis means from the independent calibration report, 5 Nov.
     * The fit should map each to +/-1 g within one raw-count quantization step.
     * This tests the arithmetic, not independent physical calibration accuracy.
     */
    const float face_means[3][2] = {
        {1.04232f, -0.96598f}, {1.00680f, -0.98380f}, {1.07188f, -0.96880f}
    };
    for (unsigned axis = 0; axis < 3; ++axis) {
        for (unsigned face = 0; face < 2; ++face) {
            memset(bytes, 0, sizeof bytes);
            put_word(bytes + axis * 2, (int16_t)lroundf(face_means[axis][face] * 16384));
            assert(hw123_decode_candidate(bytes, &sample));
            assert(fabsf(sample.corrected_g[axis] - (face ? -1 : 1)) < 0.00007f);
        }
    }

    /* Individual zero axes are valid. Raw signs and gyro must be preserved. */
    memset(bytes, 0, sizeof bytes);
    put_word(bytes + 4, 16384);
    put_word(bytes + 8, -131);
    put_word(bytes + 10, 262);
    assert(hw123_decode_candidate(bytes, &sample));
    assert(sample.raw_g[0] == 0 && sample.raw_g[1] == 0 && sample.raw_g[2] == 1);
    assert(sample.gyro_raw_dps[0] == -1 && sample.gyro_raw_dps[1] == 2);
    assert(sample.gyro_raw_dps[2] == 0);
    assert(fabsf(sample.corrected_g[2] - 0.9295529f) < 0.000001f);

    /* Only the exact all-six-zero pattern is rejected by this detector. */
    memset(bytes, 0, sizeof bytes);
    put_word(bytes + 12, 1);
    assert(hw123_decode_candidate(bytes, &sample));
    const uint8_t minimum[] = {0x80, 0x00}, maximum[] = {0x7f, 0xff};
    assert(hw123_signed_word(minimum) == -32768);
    assert(hw123_signed_word(maximum) == 32767);
    puts("PASS: report arithmetic, zero-payload rejection, individual zero axes, signed decoding, raw gyro");
}
