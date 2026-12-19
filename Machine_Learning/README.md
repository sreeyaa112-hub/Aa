# Machine Learning Practical Slips 1–29

**Course:** CS-605-MJP — Machine Learning

All 29 slips have separate folders. Each folder now contains:
- `Q1.py` — standalone Python program for Question 1.
- `Q2.py` — standalone Python program for Question 2.
- `README.md` — original question text, viva answers and run notes.

## Open a slip
Choose a slip folder below, then open `Q1.py` or `Q2.py`.

- [Slip 01](./Slip_01/README.md)
- [Slip 02](./Slip_02/README.md)
- [Slip 03](./Slip_03/README.md)
- [Slip 04](./Slip_04/README.md)
- [Slip 05](./Slip_05/README.md)
- [Slip 06](./Slip_06/README.md)
- [Slip 07](./Slip_07/README.md)
- [Slip 08](./Slip_08/README.md)
- [Slip 09](./Slip_09/README.md)
- [Slip 10](./Slip_10/README.md)
- [Slip 11](./Slip_11/README.md)
- [Slip 12](./Slip_12/README.md)
- [Slip 13](./Slip_13/README.md)
- [Slip 14](./Slip_14/README.md)
- [Slip 15](./Slip_15/README.md)
- [Slip 16](./Slip_16/README.md)
- [Slip 17](./Slip_17/README.md)
- [Slip 18](./Slip_18/README.md)
- [Slip 19](./Slip_19/README.md)
- [Slip 20](./Slip_20/README.md)
- [Slip 21](./Slip_21/README.md)
- [Slip 22](./Slip_22/README.md)
- [Slip 23](./Slip_23/README.md)
- [Slip 24](./Slip_24/README.md)
- [Slip 25](./Slip_25/README.md)
- [Slip 26](./Slip_26/README.md)
- [Slip 27](./Slip_27/README.md)
- [Slip 28](./Slip_28/README.md)
- [Slip 29](./Slip_29/README.md)

## Run in VS Code

1. Install Python and open the required slip folder in VS Code.
2. Open the terminal: **Terminal → New Terminal**.
3. Install the common libraries once:

   ```bash
   pip install -r ../requirements.txt
   ```

   If you are running a TensorFlow / CNN / RNN slip, also install:

   ```bash
   pip install -r ../requirements-deep-learning.txt
   ```

4. Run the required file:

   ```bash
   python Q1.py
   ```

   Or run `python Q2.py` for Question 2.

**Important:** Some original practical questions use named CSV files or download datasets from the internet. Those programs need the dataset mentioned in their comments/run notes; the separate `.py` files do not automatically include private or missing CSV datasets. TensorFlow programs require TensorFlow and may take longer to install/train.

The four weather-dataset programs (Slips 7, 8, 19 and 20) had line-break damage in the PDF text extraction; those broken strings have been repaired in the executable files.
