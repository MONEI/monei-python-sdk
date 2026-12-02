# flake8: noqa

# Import all APIs into this package.
# If you have many APIs here with many many models used in each API this may
# raise a `RecursionError`.
# In order to avoid this, import only the API that you directly need like:
#
#   from Monei.api.apple_pay_certificate_api import ApplePayCertificateApi
#
# or import this package, but before doing it, use:
#
#   import sys
#   sys.setrecursionlimit(n)

# Import APIs into API package:
from Monei.api.apple_pay_certificate_api import ApplePayCertificateApi
from Monei.api.apple_pay_domain_api import ApplePayDomainApi
from Monei.api.bizum_api import BizumApi
from Monei.api.cardholder_verification_api import CardholderVerificationApi
from Monei.api.checkout_sessions_api import CheckoutSessionsApi
from Monei.api.customers_api import CustomersApi
from Monei.api.pos_auth_token_api import POSAuthTokenApi
from Monei.api.payment_methods_api import PaymentMethodsApi
from Monei.api.payments_api import PaymentsApi
from Monei.api.prices_api import PricesApi
from Monei.api.products_api import ProductsApi
from Monei.api.subscriptions_api import SubscriptionsApi
from Monei.api.tax_rates_api import TaxRatesApi
from Monei.api.ucp_api import UCPApi
from Monei.api.verification_of_payee_api import VerificationOfPayeeApi
from Monei.api.webhooks_api import WebhooksApi
