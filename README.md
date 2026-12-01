# macrofit

Find which ARIMA models are significant on a time series.

## The problem

Choosing (p, q) for an ARIMA by hand means fitting many models and
checking every coefficient. macrofit does this in one call.

## Install

    pip install macrofit

## Usage

    from macrofit import search_arima

    results = search_arima(series, d=0, alpha=0.05, max_p=3, max_q=3)
    print(results)

    Example output:

       p  q         aic
    0  0  1  529.453252
    1  2  1  532.035018
    2  2  0  532.299916
    3  1  0  534.245774

## How it works

1. Tries every (p, q) up to `max_p` and `max_q`, with `d` fixed by you.
2. Keeps only models where every AR and MA coefficient is significant.
   The intercept and the noise variance are ignored.
3. Returns them sorted by AIC, lowest first.

## Notes

- You choose `d`, the number of times the series is differenced.
  Either pass raw data and set `d` (for example `d=1`), or difference
  it yourself and keep `d=0`. Don't do both.
- A model that passes the filter and ranks first fits this sample best.
  It is not guaranteed to be the "true" model.
- If nothing passes, you get a warning and an empty table. Try a higher
  alpha or larger `max_p` / `max_q`.
- Models that fail to converge are skipped.

## Roadmap

- VAR variable-combination search
- VECM, ECM, ARIMAX

## License

MIT