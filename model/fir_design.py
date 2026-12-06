import numpy as np

# ==========================================
# 1. FILTER DESIGN SPECIFICATIONS
# ==========================================

# Sampling frequency (Hz)
FS = 8000

# Lower and upper cutoff frequencies (Hz)
FC1 = 1200
FC2 = 2800

# Baseline number of filter coefficients
NUM_TAPS = 33

# Tap counts for comparative experimentation
TAP_COUNTS = [9, 17, 33, 65]

# Filter modes corresponding to the hardware MUX
FILTER_MODES = {
    "LPF": 0,  # 00 - Low-pass
    "HPF": 1,  # 01 - High-pass
    "BPF": 2,  # 10 - Band-pass
    "BSF": 3   # 11 - Band-stop
}


# ==========================================
# 2. IDEAL LOW-PASS FILTER
# ==========================================

def ideal_lowpass(num_taps, cutoff_hz, sample_rate):

    # Validate input parameters
    if sample_rate <= 0:
        raise ValueError("Sample rate must be positive")

    if num_taps <= 0:
        raise ValueError("Tap count must be positive")

    if not 0 < cutoff_hz < sample_rate / 2:
        raise ValueError("Invalid cutoff frequency")

    # Generate coefficient indices: 0 to N-1
    k = np.arange(num_taps)

    # Calculate the center of the impulse response
    # For N = 33, alpha = 16
    alpha = (num_taps - 1) / 2

    # Normalize the cutoff frequency
    fn = cutoff_hz / sample_rate

    # Generate the ideal sinc impulse response
    # h[k] = 2fn * sinc(2fn * (k - alpha))
    #
    # Subtracting alpha centers the impulse response.
    # np.sinc automatically handles sinc(0) = 1.

    h_ideal = 2 * fn * np.sinc(
        2 * fn * (k - alpha)
    )

    # Return the unwindowed coefficients
    return h_ideal


# ==========================================
# 3. CENTERED UNIT IMPULSE
# ==========================================

def centered_impulse(num_taps):

    # Require a positive, odd number of taps
    # so that the center is an integer index.
    if num_taps <= 0 or num_taps % 2 == 0:
        raise ValueError("Tap count must be positive and odd")

    # Calculate the integer center index
    alpha = (num_taps - 1) // 2

    # Initialize an array containing only zeros
    delta = np.zeros(num_taps)

    # Set the center element to one
    delta[alpha] = 1.0

    # Return the centered unit impulse
    return delta


# ==========================================
# 4. FUNCTION VERIFICATION
# ==========================================

if __name__ == "__main__":

    # Generate the ideal low-pass coefficients
    coefficients = ideal_lowpass(
        NUM_TAPS,
        FC1,
        FS
    )

    # Calculate the center index
    center = (NUM_TAPS - 1) // 2

    print("\nLOW-PASS FILTER VERIFICATION")
    print("----------------------------")

    # Display the generated coefficients
    print("Coefficients:", coefficients)

    # Verify coefficient count
    print("Number of taps:", len(coefficients))

    # Verify the center coefficient
    print("Center coefficient:", coefficients[center])

    # Verify symmetry by comparing the array
    # against its reversed representation
    print(
        "Symmetric:",
        np.allclose(coefficients, coefficients[::-1])
    )

    print("\nCENTERED IMPULSE VERIFICATION")
    print("-----------------------------")

    # Generate a nine-tap impulse for testing
    delta = centered_impulse(9)

    print("Impulse:", delta)

    # Confirm that exactly one unit is present
    print("Impulse sum:", np.sum(delta))

    # Verify impulse symmetry
    print("Symmetric:", np.allclose(delta, delta[::-1]))