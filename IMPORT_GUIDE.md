# Affirmations Data Import Guide

## Files Generated

1. **`affirmations_data.csv`** - CSV file with 1000 rows of sample affirmation data
2. **`generate_affirmations.py`** - Python script to generate the data (can be rerun to create new data)

## CSV Structure

The CSV file contains the following columns matching the `affirmation` table schema:

- **id**: UUID (unique identifier)
- **content**: Affirmation text (100 unique affirmations)
- **tags**: PostgreSQL array format `{tag1,tag2,tag3}` (1-5 tags per affirmation)
- **last_updated**: Timestamp in format `YYYY-MM-DD HH:MM:SS`

## Sample Tags Used

The data includes 30 different tags:
- motivation, positivity, confidence, gratitude, self-love
- success, happiness, peace, strength, courage
- growth, abundance, health, wellness, mindfulness
- resilience, empowerment, joy, healing, inspiration
- balance, creativity, focus, determination, optimism
- self-care, compassion, forgiveness, acceptance, transformation

## Import Instructions

### Using `\copy` in psql

1. **Connect to your database:**
   ```bash
   psql -U da_user -d daily_affirmation_db
   ```

2. **Import the data:**
   ```sql
   \copy affirmation(id, content, tags, last_updated) FROM '/Users/pdhingra/workspace/daily-affirmation-api/affirmations_data.csv' WITH (FORMAT csv, HEADER true);
   ```

   Or if you're already in the directory:
   ```sql
   \copy affirmation(id, content, tags, last_updated) FROM 'affirmations_data.csv' WITH (FORMAT csv, HEADER true);
   ```

3. **Verify the import:**
   ```sql
   SELECT COUNT(*) FROM affirmation;
   SELECT * FROM affirmation LIMIT 5;
   SELECT * FROM affirmation WHERE tags @> ARRAY['motivation'];
   ```

## Regenerating Data

If you need to generate new data or a different number of rows:

```bash
python3 generate_affirmations.py
```

To modify the number of rows, edit the script and change the parameter in the `generate_affirmations()` function call.

## Notes

- The CSV uses standard PostgreSQL array syntax for the tags column
- Timestamps are distributed randomly over the past 365 days
- Each affirmation has 1-5 randomly selected tags
- The data is ready to import without any modifications
