#ifndef HW123_CANDIDATE_H
#define HW123_CANDIDATE_H

#include <stdbool.h>
#include <stdint.h>

/* Bench-only, 5 November 2026 candidate for Joseph's HW-123 at +/-2 g.
 * Not a calibration for other modules or ESP-Drone's +/-16 g configuration.
 */
typedef struct {
    float raw_g[3];
    float corrected_g[3];
    float gyro_raw_dps[3];
} hw123_sample_t;

static inline int16_t hw123_signed_word(const uint8_t *bytes)
{
    const int32_t word = ((uint32_t)bytes[0] << 8) | bytes[1];
    return (int16_t)(word >= 32768 ? word - 65536 : word);
}

/* False identifies the observed all-six-channel-zero fault, not every possible
 * sensor fault. Temperature bytes do not participate. Never correct invalid
 * input: offsets would turn a zero payload into plausible nonzero readings.
 */
static inline bool hw123_decode_candidate(const uint8_t bytes[14], hw123_sample_t *sample)
{
    static const float offset[3] = {0.03817f, 0.01150f, 0.05154f};
    static const float scale[3] = {1.00415f, 0.99530f, 1.02034f};
    int16_t accel[3], gyro[3];
    bool any_nonzero = false;
    for (unsigned axis = 0; axis < 3; ++axis) {
        accel[axis] = hw123_signed_word(bytes + 2 * axis);
        gyro[axis] = hw123_signed_word(bytes + 8 + 2 * axis);
        any_nonzero |= accel[axis] != 0 || gyro[axis] != 0;
    }
    *sample = (hw123_sample_t){0};
    if (!any_nonzero) return false;
    for (unsigned axis = 0; axis < 3; ++axis) {
        sample->raw_g[axis] = accel[axis] / 16384.0f;
        sample->corrected_g[axis] = (sample->raw_g[axis] - offset[axis]) / scale[axis];
        sample->gyro_raw_dps[axis] = gyro[axis] / 131.0f;
    }
    return true;
}

#endif
