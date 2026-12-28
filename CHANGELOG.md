# Changelog

## [2.14.1](https://github.com/MONEI/monei-python-sdk/compare/v2.14.0...v2.14.1) (2026-12-28)

# [2.14.0](https://github.com/MONEI/monei-python-sdk/compare/v2.13.0...v2.14.0) (2026-12-15)


### Features

* add the CURRENCY_SELECT next action type ([#22](https://github.com/MONEI/monei-python-sdk/issues/22)) ([4ab2890](https://github.com/MONEI/monei-python-sdk/commit/4ab289057d13ad5bc76b0ede7129f6b6013f9ed6))

# [2.13.0](https://github.com/MONEI/monei-python-sdk/compare/v2.12.0...v2.13.0) (2026-12-15)


### Features

* add retryAdvice and retryAfter to Payment ([#21](https://github.com/MONEI/monei-python-sdk/issues/21)) ([e503977](https://github.com/MONEI/monei-python-sdk/commit/e503977747d04cb0d62b685b7f5d51ea64003f03))

# [2.12.0](https://github.com/MONEI/monei-python-sdk/compare/v2.11.0...v2.12.0) (2026-12-02)


### Features

* add the Webhooks API ([43cdf23](https://github.com/MONEI/monei-python-sdk/commit/43cdf239a188bdac2287d1379883613899658811))

# [2.11.0](https://github.com/MONEI/monei-python-sdk/compare/v2.10.0...v2.11.0) (2026-11-24)


### Bug Fixes

* mask every card model found by its schema ([273552e](https://github.com/MONEI/monei-python-sdk/commit/273552ea75caa05e451ca936876c905702102581))
* mask the card number and CVC in the card model's repr ([28f260a](https://github.com/MONEI/monei-python-sdk/commit/28f260a2567fe4827d4f0e0fa1eeb61cad7b62f6))


### Features

* add the Checkout Sessions API ([5621f69](https://github.com/MONEI/monei-python-sdk/commit/5621f6966fd7957b42a15bc45320765544c10a96))

# [2.10.0](https://github.com/MONEI/monei-python-sdk/compare/v2.9.0...v2.10.0) (2026-11-16)


### Bug Fixes

* keep order_id a plain string ([a126aee](https://github.com/MONEI/monei-python-sdk/commit/a126aee3aae5b1b4c910f2c856bef878f3c6c1bc))


### Features

* add the Products, Prices and Tax rates APIs ([74dd627](https://github.com/MONEI/monei-python-sdk/commit/74dd6272a875b658404b78f92b0c8438f570023e))

# [2.9.0](https://github.com/MONEI/monei-python-sdk/compare/v2.8.0...v2.9.0) (2026-11-16)


### Bug Fixes

* verify a bytes body as its text ([6f39a45](https://github.com/MONEI/monei-python-sdk/commit/6f39a453708249da3cf4b0de385499adc4ccbcbf))


### Features

* verify v2 webhook and callback signatures with a signing secret ([fff95c7](https://github.com/MONEI/monei-python-sdk/commit/fff95c7c9ed03aeee8d4b32e6201012cef112cdf))

# [2.8.0](https://github.com/MONEI/monei-python-sdk/compare/v2.7.1...v2.8.0) (2026-10-02)


### Features

* add the Customers API and customerId fields ([a9e7026](https://github.com/MONEI/monei-python-sdk/commit/a9e7026b4fcc1084f549635a68345cfd4ba06837))

## [2.7.1](https://github.com/MONEI/monei-python-sdk/compare/v2.7.0...v2.7.1) (2026-09-29)


### Bug Fixes

* accept the INSTALLMENT_SELECT next action type ([#14](https://github.com/MONEI/monei-python-sdk/issues/14)) ([c54ae67](https://github.com/MONEI/monei-python-sdk/commit/c54ae67e066cf8a53753c6b5d10e337db727d366))

# [2.7.0](https://github.com/MONEI/monei-python-sdk/compare/v2.6.0...v2.7.0) (2026-09-21)


### Features

* add subscription proration and the preview endpoint ([02bd9ee](https://github.com/MONEI/monei-python-sdk/commit/02bd9ee99d4a911e3811f4e9ae62c9b3accb7502))
* regenerate from OpenAPI v1.12.2 ([8045e35](https://github.com/MONEI/monei-python-sdk/commit/8045e35bffa462a705ef5b9acd71bee1965b6564))

# [2.6.0](https://github.com/MONEI/monei-python-sdk/compare/v2.5.5...v2.6.0) (2026-07-02)


### Features

* add trialAmount and trialIntervalCount to subscriptions ([9a4165b](https://github.com/MONEI/monei-python-sdk/commit/9a4165be6c3faf4c588026e71fee0adaf8db2869))

## [2.5.5](https://github.com/MONEI/monei-python-sdk/compare/v2.5.4...v2.5.5) (2026-05-26)


### Bug Fixes

* regenerate from openapi v1.9.0 ([3a7eea1](https://github.com/MONEI/monei-python-sdk/commit/3a7eea125633cdc29503079b35745e527a456ff6))

## [2.5.4](https://github.com/MONEI/monei-python-sdk/compare/v2.5.3...v2.5.4) (2026-03-30)


### Features

* expose POSAuthTokenApi on MoneiClient ([d822593](https://github.com/MONEI/monei-python-sdk/commit/d822593d310aec337a929a68f93d93297b60c058))

## [2.5.3](https://github.com/MONEI/monei-python-sdk/compare/v2.5.2...v2.5.3) (2026-03-30)

## <small>2.5.2 (2026-01-21)</small>

* chore: update OpenAPI document version to 1.8.3 ([dfc2c93](https://github.com/MONEI/monei-python-sdk/commit/dfc2c93))

## <small>2.5.1 (2025-12-02)</small>

* chore: update OpenAPI document version to 1.8.1 and add new test for Apple Pay certificates response ([1cf7ee3](https://github.com/MONEI/monei-python-sdk/commit/1cf7ee3))

## 2.5.0 (2025-12-01)

* chore: downgrade @release-it/conventional-changelog and update dependencies ([ddef383](https://github.com/MONEI/monei-python-sdk/commit/ddef383))
* chore: update dependencies and package manager ([e9608e4](https://github.com/MONEI/monei-python-sdk/commit/e9608e4))
* feat: add Apple Pay Certificate API and tests ([2d4b715](https://github.com/MONEI/monei-python-sdk/commit/2d4b715))

## 2.4.0 (2025-11-11)

* feat: add Bizum as a payment method to SubscriptionPaymentMethod interface ([767ee36](https://github.com/MONEI/monei-python-sdk/commit/767ee36))

## <small>2.3.8 (2025-11-11)</small>

* chore: update subscription API to include allowed payment methods in requests and responses ([e401c30](https://github.com/MONEI/monei-python-sdk/commit/e401c30))

## <small>2.3.7 (2025-09-15)</small>

* chore: format user agent string for improved readability ([3ca548b](https://github.com/MONEI/monei-python-sdk/commit/3ca548b))
* chore: update package manager to yarn@4.9.4 and enhance user agent format to include Python version ([da1ddea](https://github.com/MONEI/monei-python-sdk/commit/da1ddea))

## <small>2.3.6 (2025-08-27)</small>

* chore: update SDK to OpenAPI specification version 1.7.3 ([9ae0a7e](https://github.com/MONEI/monei-python-sdk/commit/9ae0a7e))

## <small>2.3.5 (2025-08-26)</small>

* chore: update SDK to OpenAPI specification version 1.7.2 ([d5a2a22](https://github.com/MONEI/monei-python-sdk/commit/d5a2a22))

## <small>2.3.4 (2025-05-29)</small>

* chore: update SDK to OpenAPI specification version 1.7.0 ([f8a3180](https://github.com/MONEI/monei-python-sdk/commit/f8a3180))

## <small>2.3.3 (2025-05-28)</small>

* chore: update SDK to OpenAPI specification version 1.6.4 ([ca8ea9b](https://github.com/MONEI/monei-python-sdk/commit/ca8ea9b))
* refactor: streamline imports in README.md ([1f6e88b](https://github.com/MONEI/monei-python-sdk/commit/1f6e88b))

## <small>2.3.2 (2025-04-16)</small>

* chore: update SDK to OpenAPI specification version 1.6.1 ([9a649be](https://github.com/MONEI/monei-python-sdk/commit/9a649be))

## <small>2.3.1 (2025-03-14)</small>

* chore: update SDK to OpenAPI specification version 1.6.0 ([f1214e5](https://github.com/MONEI/monei-python-sdk/commit/f1214e5))
* fix: resolve Black formatter installation issue ([3be582e](https://github.com/MONEI/monei-python-sdk/commit/3be582e))
* test: Add comprehensive model serialization and REST client tests ([7e324a0](https://github.com/MONEI/monei-python-sdk/commit/7e324a0))

## 2.3.0 (2025-03-11)

* feat: Add retry configuration method to MoneiClient ([0440265](https://github.com/MONEI/monei-python-sdk/commit/0440265))
* test: Enhance test coverage for API methods and error handling ([67bbd50](https://github.com/MONEI/monei-python-sdk/commit/67bbd50))

## 2.2.0 (2025-03-11)

* feat: Update SDK to OpenAPI specification version 1.5.8 ([35bd7e1](https://github.com/MONEI/monei-python-sdk/commit/35bd7e1))
* refactor: Simplify signature verification and update commitlint config ([da7bea9](https://github.com/MONEI/monei-python-sdk/commit/da7bea9))

## 2.1.0 (2025-03-08)

* feat: Update SDK to OpenAPI specification version 1.5.7 ([39ace3a](https://github.com/MONEI/monei-python-sdk/commit/39ace3a))
* docs: Remove external documentation link from README ([766db44](https://github.com/MONEI/monei-python-sdk/commit/766db44))
* chore: Add commitlint and conventional changelog configuration ([04fa1f3](https://github.com/MONEI/monei-python-sdk/commit/04fa1f3))

All notable changes to this project will be documented in this file.
