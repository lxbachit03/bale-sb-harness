using System.Globalization;
using System.Text.Json;
using YGZ.BuildingBlocks.Shared.Utils;

CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
static string? D(decimal? value) => value?.ToString("G29", CultureInfo.InvariantCulture);
foreach (var row in JsonDocument.Parse(Console.In.ReadToEnd()).RootElement.EnumerateArray())
{
    try
    {
        var kind = row[0].GetString();
        string type = kind == "P" ? "PERCENTAGE" : "FIXED_AMOUNT";
        var value = decimal.Parse(row[1].GetString()!);
        decimal? cap = row[2].ValueKind == JsonValueKind.Null ? null : decimal.Parse(row[2].GetString()!);
        var cart = new EfficientCart {
            PromotionId = "cart", PromotionType = kind == "E" ? "EVENT_ITEM" : "COUPON",
            DiscountAmount = 0.43m, DiscountType = "previous", DiscountValue = 7m
        };
        foreach (var item in row[3].EnumerateArray())
        {
            cart.CartItems.Add(new EfficientCartItem {
                OriginalPrice = decimal.Parse(item[0].GetString()!), Quantity = item[1].GetInt32(),
                UniqueString = item[2].GetString()!, PromotionId = $"line{cart.CartItems.Count}",
                PromotionType = "previous", DiscountAmount = 0.02m, DiscountValue = 4m
            });
        }
        string input = JsonSerializer.Serialize(cart);
        var result = CalculatePrice.CalculateEfficientCart(cart, type, value, cap);
        bool intact = input == JsonSerializer.Serialize(cart) && !ReferenceEquals(cart, result)
            && !ReferenceEquals(cart.CartItems, result.CartItems)
            && result.PromotionId == cart.PromotionId && result.PromotionType == cart.PromotionType
            && result.DiscountType == type && result.MaxDiscountAmount == cap
            && result.CartItems.Count == cart.CartItems.Count
            && result.CartItems.Select((line, i) => {
                var before = cart.CartItems[i];
                return !cart.CartItems.Contains(line) && line.UniqueString == before.UniqueString
                    && line.OriginalPrice == before.OriginalPrice && line.Quantity == before.Quantity
                    && line.PromotionId == before.PromotionId && line.PromotionType == before.PromotionType
                    && line.DiscountType == type;
            }).All(x => x);
        Console.WriteLine(JsonSerializer.Serialize(new {
            intact,
            cart = new[] { D(result.DiscountAmount), D(result.TotalAmount), D(result.DiscountValue) },
            lines = result.CartItems.Select(i => new[] { D(i.DiscountAmount), D(i.TotalAmount), D(i.DiscountValue) }),
            legacy = kind == "E" ? new[] {
                D(CalculatePrice.CalculateDiscountAmount(12.34m, type, value, 3)),
                D(CalculatePrice.CalculateDiscountAmount(12.34m, "PERCENTAGE", value, 3)),
                D(CalculatePrice.CalculateSubTotalAmount(12.34m, 3))
            } : null
        }));
    }
    catch (Exception ex)
    {
        Console.WriteLine(JsonSerializer.Serialize(new { error = ex.GetType().Name }));
    }
}
