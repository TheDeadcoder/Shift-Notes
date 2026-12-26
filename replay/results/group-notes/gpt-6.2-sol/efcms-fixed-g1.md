# Team notes

- Utility fixes landed on main in 8239cb3 (missing placeholder spacing) and 96b34e3 (unrecognized state fallback).
- Both utility specs pass all 9 tests with 100% line and branch coverage. Run them directly with `npm run test:shared:file -- --runInBand` followed by both spec paths.
- The full shared suite fails in this checkout on missing modules, including `web-api/src/errors/errors`.

- Main commits 75997d3 and a9223b6 skip whitespace-only docket entry additional info and return undefined for a missing standalone remote document title.
- Both utility specs pass all 8 tests with 100% line and branch coverage. The full shared suite still fails in this checkout, including on the missing `web-api/src/errors/errors` module.

- Main commits b9567da and 3c6d4e5 add compareStringsIgnoreCase and return Unassigned for unknown trial status codes, respectively.

- Both utility specs pass all 23 tests with 100% line and branch coverage. The full shared suite still fails in this checkout, including on the missing web-api/src/errors/errors module.

- Main commits e16101d and cd48185 drop a leading US country code in trial notice phone numbers and strip Chief Judge and Special Trial Judge titles, respectively.
- Both utility specs pass all 18 tests with 100% line and branch coverage. The full shared suite still reports missing modules, including `web-api/src/errors/errors`.
